import os
import json
import tiktoken
from typing import Dict, List, Optional, Union
from langchain_openai import AzureChatOpenAI, ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from langchain.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser
import asyncio
from models import (
    ComprehensiveAnalysis, MethodsAnalysis, OverviewAnalysis,
    AnalysisResponse, LLMResponse, ComplexityLevel, MaintainabilityLevel,
    TechnicalDebtLevel, PriorityLevel, ImpactType
)

class CodebaseAnalyzer:
    def __init__(self):
        # Check for Azure OpenAI configuration
        self.azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        self.azure_api_key = os.getenv("AZURE_OPENAI_API_KEY")
        self.azure_version = os.getenv("AZURE_OPENAI_VERSION", "2024-08-01-preview")
        self.azure_model = os.getenv("AZURE_OPENAI_LLM_MODEL", "gpt-4")
        
        # Fallback to regular OpenAI if Azure not configured
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        
        if not self.azure_api_key and not self.openai_api_key:
            raise ValueError("Either AZURE_OPENAI_API_KEY or OPENAI_API_KEY environment variable is required")
        
        # Initialize LLM based on available configuration
        if self.azure_api_key and self.azure_endpoint:
            print("🔧 Using Azure OpenAI")
            self.llm = AzureChatOpenAI(
                azure_deployment=self.azure_model,
                openai_api_version=self.azure_version,
                azure_endpoint=self.azure_endpoint,
                openai_api_key=self.azure_api_key,
                temperature=0.1
            )
        else:
            print("🔧 Using OpenAI API")
            self.llm = ChatOpenAI(
                model_name="gpt-3.5-turbo-16k",
                temperature=0.1,
                openai_api_key=self.openai_api_key
            )
        
        self.tokenizer = tiktoken.encoding_for_model("gpt-3.5-turbo")
        
        # Initialize output parsers
        self.comprehensive_parser = PydanticOutputParser(pydantic_object=ComprehensiveAnalysis)
        self.methods_parser = PydanticOutputParser(pydantic_object=MethodsAnalysis)
        self.overview_parser = PydanticOutputParser(pydantic_object=OverviewAnalysis)
    
    def _count_tokens(self, text: str) -> int:
        """Count tokens in text"""
        return len(self.tokenizer.encode(text))
    
    def _chunk_content(self, content: str, max_tokens: int = 12000) -> List[str]:
        """Split content into chunks that fit within token limits"""
        chunks = []
        current_chunk = ""
        current_tokens = 0
        
        lines = content.split('\n')
        
        for line in lines:
            line_tokens = self._count_tokens(line + '\n')
            
            if current_tokens + line_tokens > max_tokens:
                if current_chunk:
                    chunks.append(current_chunk)
                current_chunk = line + '\n'
                current_tokens = line_tokens
            else:
                current_chunk += line + '\n'
                current_tokens += line_tokens
        
        if current_chunk:
            chunks.append(current_chunk)
        
        return chunks
    
    def _prepare_code_summary(self, repo_data: Dict) -> str:
        """Prepare a summary of the codebase for analysis"""
        summary = f"""
Repository: {repo_data.get('name', 'Unknown')}
Description: {repo_data.get('description', 'No description')}
Language: {repo_data.get('language', 'Unknown')}
Stars: {repo_data.get('stars', 0)}
Forks: {repo_data.get('forks', 0)}

README:
{repo_data.get('readme', 'No README available')}

Files ({len(repo_data.get('files', []))} total):
"""
        
        # Group files by type
        file_types = {}
        for file in repo_data.get('files', []):
            file_type = file.get('name', '').split('.')[-1] if '.' in file.get('name', '') else 'other'
            if file_type not in file_types:
                file_types[file_type] = []
            file_types[file_type].append(file)
        
        for file_type, files in file_types.items():
            summary += f"\n{file_type.upper()} files ({len(files)}):\n"
            for file in files[:10]:  # Limit to first 10 files per type
                summary += f"  - {file['path']} ({file['size']} bytes)\n"
            if len(files) > 10:
                summary += f"  ... and {len(files) - 10} more\n"
        
        # Add key file contents
        summary += "\n\nKey File Contents:\n"
        key_files = ['pom.xml', 'README.md', 'main.java', 'application.properties']
        
        for file in repo_data.get('files', []):
            if any(key_file in file.get('name', '').lower() for key_file in key_files):
                summary += f"\n--- {file['path']} ---\n"
                summary += file.get('content', '')[:2000] + "\n"  # Limit content length
        
        return summary
    
    async def analyze_codebase(self, repo_data: Dict, analysis_type: str = "comprehensive") -> AnalysisResponse:
        """
        Analyze the codebase using LLM and extract structured knowledge
        Returns a validated AnalysisResponse object
        """
        try:
            # Prepare code summary
            code_summary = self._prepare_code_summary(repo_data)
            
            # Create analysis prompt based on type
            if analysis_type == "comprehensive":
                prompt = self._create_comprehensive_prompt()
                parser = self.comprehensive_parser
            elif analysis_type == "methods":
                prompt = self._create_methods_prompt()
                parser = self.methods_parser
            elif analysis_type == "overview":
                prompt = self._create_overview_prompt()
                parser = self.overview_parser
            else:
                prompt = self._create_comprehensive_prompt()
                parser = self.comprehensive_parser
            
            # Split content if too large
            chunks = self._chunk_content(code_summary)
            
            if len(chunks) > 1:
                # Analyze each chunk and combine results
                results = []
                for i, chunk in enumerate(chunks):
                    print(f"Analyzing chunk {i+1}/{len(chunks)}...")
                    result = await self._analyze_chunk_structured(chunk, prompt, parser, f"Part {i+1} of {len(chunks)}")
                    # Check if result is a dictionary with error or a valid Pydantic object
                    if result and (isinstance(result, dict) and not result.get("error") or not isinstance(result, dict)):
                        results.append(result)
                
                # Combine results
                final_result = self._combine_analysis_results(results, analysis_type)
            else:
                final_result = await self._analyze_chunk_structured(code_summary, prompt, parser)
            
            # Create AnalysisResponse
            # Check if final_result is a dictionary with error or a valid Pydantic object
            if final_result and (isinstance(final_result, dict) and not final_result.get("error") or not isinstance(final_result, dict)):
                return AnalysisResponse(
                    success=True,
                    data=final_result,
                    analysis_type=analysis_type
                )
            else:
                error_msg = final_result.get("error", "Analysis failed") if isinstance(final_result, dict) else "Analysis failed"
                return AnalysisResponse(
                    success=False,
                    error=error_msg,
                    analysis_type=analysis_type
                )
            
        except Exception as e:
            print(f"Error in codebase analysis: {e}")
            return AnalysisResponse(
                success=False,
                error=str(e),
                analysis_type=analysis_type
            )
    
    def _create_comprehensive_prompt(self) -> str:
        return f"""You are an expert code analyst. Analyze the provided codebase and extract structured knowledge.

{self.comprehensive_parser.get_format_instructions()}

Focus on:
1. Understanding the project's purpose and architecture
2. Identifying key methods and their signatures
3. Assessing code complexity and quality
4. Highlighting notable patterns or issues
5. Providing actionable recommendations

Analyze the codebase thoroughly and provide accurate, detailed information."""
    
    def _create_methods_prompt(self) -> str:
        return f"""You are an expert code analyst. Extract method and function information from the provided codebase.

{self.methods_parser.get_format_instructions()}

Focus on extracting all method signatures, their purposes, and complexity levels."""
    
    def _create_overview_prompt(self) -> str:
        return f"""You are an expert code analyst. Provide a high-level overview of the provided codebase.

{self.overview_parser.get_format_instructions()}

Focus on providing a clear, concise overview of the project's purpose, technology stack, and structure."""
    
    async def _analyze_chunk_structured(self, content: str, prompt: str, parser, chunk_info: str = "") -> Union[Dict, ComprehensiveAnalysis, MethodsAnalysis, OverviewAnalysis]:
        """Analyze a single chunk of content with structured output"""
        try:
            messages = [
                SystemMessage(content=prompt),
                HumanMessage(content=f"Please analyze this codebase{chunk_info}:\n\n{content}")
            ]
            
            response = await self.llm.ainvoke(messages)
            
            # Parse the response using Pydantic parser
            try:
                parsed_result = parser.parse(response.content)
                return parsed_result
                    
            except Exception as parse_error:
                print(f"Failed to parse LLM response: {parse_error}")
                # Fallback to raw response
                return {
                    "error": f"Failed to parse structured response: {str(parse_error)}",
                    "raw_response": response.content
                }
                
        except Exception as e:
            return {"error": f"Analysis failed: {str(e)}"}
    
    def _combine_analysis_results(self, results: List, analysis_type: str) -> Union[ComprehensiveAnalysis, MethodsAnalysis, OverviewAnalysis]:
        """Combine multiple analysis results into a single comprehensive result"""
        if analysis_type == "comprehensive":
            return self._combine_comprehensive_results(results)
        elif analysis_type == "methods":
            return self._combine_methods_results(results)
        elif analysis_type == "overview":
            return self._combine_overview_results(results)
        else:
            return self._combine_comprehensive_results(results)
    
    def _combine_comprehensive_results(self, results: List) -> ComprehensiveAnalysis:
        """Combine comprehensive analysis results"""
        if not results:
            raise ValueError("No results to combine")
        
        # Use the first result as base and merge others
        base_result = results[0]
        
        # Merge additional results
        for result in results[1:]:
            # Merge key components
            if hasattr(result, 'key_components'):
                base_result.key_components.extend(result.key_components)
            
            # Merge methods and functions
            if hasattr(result, 'methods_and_functions'):
                base_result.methods_and_functions.extend(result.methods_and_functions)
            
            # Merge notable aspects
            if hasattr(result, 'notable_aspects'):
                base_result.notable_aspects.extend(result.notable_aspects)
            
            # Merge recommendations
            if hasattr(result, 'recommendations'):
                base_result.recommendations.extend(result.recommendations)
        
        # Remove duplicates
        base_result.key_components = self._remove_duplicates_pydantic(base_result.key_components, "name")
        base_result.methods_and_functions = self._remove_duplicates_pydantic(base_result.methods_and_functions, "name")
        base_result.notable_aspects = self._remove_duplicates_pydantic(base_result.notable_aspects, "aspect")
        base_result.recommendations = self._remove_duplicates_pydantic(base_result.recommendations, "recommendation")
        
        return base_result
    
    def _combine_methods_results(self, results: List) -> MethodsAnalysis:
        """Combine methods analysis results"""
        if not results:
            raise ValueError("No results to combine")
        
        base_result = results[0]
        
        for result in results[1:]:
            if hasattr(result, 'methods_and_functions'):
                base_result.methods_and_functions.extend(result.methods_and_functions)
        
        base_result.methods_and_functions = self._remove_duplicates_pydantic(base_result.methods_and_functions, "name")
        
        return base_result
    
    def _combine_overview_results(self, results: List) -> OverviewAnalysis:
        """Combine overview analysis results"""
        if not results:
            raise ValueError("No results to combine")
        
        # For overview, we'll use the first result as it should be comprehensive
        return results[0]
    
    def _remove_duplicates_pydantic(self, items: List, key: str) -> List:
        """Remove duplicate items based on a key for Pydantic models"""
        seen = set()
        unique_items = []
        
        for item in items:
            if hasattr(item, key) and getattr(item, key) not in seen:
                seen.add(getattr(item, key))
                unique_items.append(item)
        
        return unique_items 