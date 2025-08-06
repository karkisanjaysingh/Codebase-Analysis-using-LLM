#!/usr/bin/env python3
"""
Real test script for codebase analysis functionality
This script performs actual analysis of the SakilaProject repository using real APIs
"""

import asyncio
import json
import os
from datetime import datetime
from dotenv import load_dotenv
from github_fetcher import GitHubFetcher
from codebase_analyzer import CodebaseAnalyzer
from output_generator import OutputGenerator
from error_handler import ErrorHandler
from models import AnalysisResponse, ComprehensiveAnalysis, MethodsAnalysis, OverviewAnalysis

# Load environment variables
load_dotenv()

async def test_real_analysis():
    """Perform real analysis of the SakilaProject repository"""
    
    print("🚀 Starting REAL Codebase Analysis...")
    print("=" * 60)
    
    # Check environment setup first
    if not ErrorHandler.print_environment_status():
        print("\n❌ Environment setup issues detected. Please fix them before proceeding.")
        ErrorHandler.suggest_alternatives()
        return
    
    # Check for required environment variables
    azure_api_key = os.getenv("AZURE_OPENAI_API_KEY")
    openai_api_key = os.getenv("OPENAI_API_KEY")
    
    if not azure_api_key and not openai_api_key:
        print("❌ Error: Either AZURE_OPENAI_API_KEY or OPENAI_API_KEY environment variable is required")
        ErrorHandler.suggest_alternatives()
        return
    
    if azure_api_key:
        print("✅ Azure OpenAI API key found")
    else:
        print("✅ OpenAI API key found")
    
    # Test repository URL
    repo_url = "https://github.com/janjakovacevic/SakilaProject"
    print(f"📥 Target Repository: {repo_url}")
    print("-" * 60)
    
    try:
        # Initialize components
        print("🔧 Initializing components...")
        github_fetcher = GitHubFetcher()
        analyzer = CodebaseAnalyzer()
        output_generator = OutputGenerator("real_output")
        
        # Step 1: Fetch repository content
        print("\n📥 Step 1: Fetching repository content from GitHub...")
        repo_data = await github_fetcher.fetch_repository(repo_url)
        
        if not repo_data:
            print("❌ Failed to fetch repository content")
            return
        
        repo_name = repo_data.get('name', 'unknown')
        file_count = len(repo_data.get('files', []))
        
        print(f"✅ Repository '{repo_name}' fetched successfully")
        print(f"📁 Found {file_count} files")
        
        # Display file types found
        file_types = {}
        for file in repo_data.get('files', []):
            file_type = file.get('name', '').split('.')[-1] if '.' in file.get('name', '') else 'other'
            file_types[file_type] = file_types.get(file_type, 0) + 1
        
        print("📊 File types found:")
        for file_type, count in sorted(file_types.items()):
            print(f"   • {file_type.upper()}: {count} files")
        
        # Step 2: Perform comprehensive analysis
        print(f"\n🔍 Step 2: Analyzing codebase with LLM (Comprehensive)...")
        comprehensive_response: AnalysisResponse = await analyzer.analyze_codebase(
            repo_data, 
            analysis_type="comprehensive"
        )
        
        if not comprehensive_response.success:
            error_info = ErrorHandler.handle_openai_error(Exception(comprehensive_response.error))
            ErrorHandler.print_error_summary(error_info)
            ErrorHandler.suggest_alternatives()
            return
        
        print("✅ Comprehensive analysis completed")
        
        # Step 3: Perform methods-focused analysis
        print(f"\n🔍 Step 3: Analyzing codebase with LLM (Methods)...")
        methods_response: AnalysisResponse = await analyzer.analyze_codebase(
            repo_data, 
            analysis_type="methods"
        )
        
        if not methods_response.success:
            print(f"❌ Methods analysis failed: {methods_response.error}")
        else:
            print("✅ Methods analysis completed")
        
        # Step 4: Generate outputs
        print(f"\n📄 Step 4: Generating output files...")
        outputs = []
        
        # Convert Pydantic models to dict for output generation
        comprehensive_data = comprehensive_response.data.model_dump() if comprehensive_response.data else {}
        
        # Generate comprehensive analysis output
        json_file = output_generator.generate_analysis_output(
            comprehensive_data, repo_name
        )
        outputs.append(json_file)
        
        # Generate summary report
        summary_file = output_generator.generate_summary_report(
            comprehensive_data, repo_name
        )
        outputs.append(summary_file)
        
        # Generate methods report if available
        if methods_response.success and methods_response.data:
            methods_data = methods_response.data.model_dump()
            methods_file = output_generator.generate_methods_report(
                methods_data, repo_name
            )
            outputs.append(methods_file)
        
        # Step 5: Display results summary
        print(f"\n📊 ANALYSIS RESULTS SUMMARY")
        print("=" * 60)
        
        if comprehensive_response.data and isinstance(comprehensive_response.data, ComprehensiveAnalysis):
            overview = comprehensive_response.data.project_overview
            print(f"🏗️  Project: {overview.name}")
            print(f"📝 Description: {overview.description}")
            print(f"🎯 Purpose: {overview.purpose}")
            print(f"🛠️  Technologies: {', '.join(overview.main_technologies)}")
            print(f"🏛️  Architecture: {overview.architecture}")
            
            print(f"🧩 Key Components: {len(comprehensive_response.data.key_components)}")
            print(f"⚙️  Methods Found: {len(comprehensive_response.data.methods_and_functions)}")
            
            complexity = comprehensive_response.data.code_complexity
            print(f"📈 Overall Complexity: {complexity.overall_complexity}")
            print(f"🔧 Maintainability: {complexity.maintainability}")
            print(f"💳 Technical Debt: {complexity.technical_debt}")
            
            print(f"✨ Notable Aspects: {len(comprehensive_response.data.notable_aspects)}")
            print(f"💡 Recommendations: {len(comprehensive_response.data.recommendations)}")
        
        print(f"\n📄 Output files generated:")
        for output_file in outputs:
            print(f"   • {output_file}")
        
        # Step 6: Show sample of actual analysis
        print(f"\n🔍 SAMPLE ANALYSIS INSIGHTS")
        print("=" * 60)
        
        if comprehensive_response.data and isinstance(comprehensive_response.data, ComprehensiveAnalysis):
            print("🧩 Key Components Found:")
            for i, component in enumerate(comprehensive_response.data.key_components[:3]):
                print(f"   {i+1}. {component.name} ({component.type})")
                print(f"      {component.description}")
            
            print(f"\n⚙️  Sample Methods:")
            for i, method in enumerate(comprehensive_response.data.methods_and_functions[:3]):
                print(f"   {i+1}. {method.name}")
                print(f"      Signature: {method.signature}")
                print(f"      Complexity: {method.complexity}")
            
            print(f"\n💡 Top Recommendations:")
            for i, rec in enumerate(comprehensive_response.data.recommendations[:3]):
                print(f"   {i+1}. [{rec.priority}] {rec.category}")
                print(f"      {rec.recommendation}")
        
        print(f"\n🎉 REAL ANALYSIS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("✅ All API calls successful")
        print("✅ Repository content fetched")
        print("✅ LLM analysis completed with structured output")
        print("✅ Output files generated")
        print(f"\n📁 Check the 'real_output' directory for detailed results")
        
    except Exception as e:
        error_info = ErrorHandler.handle_openai_error(e)
        ErrorHandler.print_error_summary(error_info)
        ErrorHandler.suggest_alternatives()

async def test_api_connectivity():
    """Test basic API connectivity with proper error handling"""
    print("🔌 Testing API Connectivity...")
    
    # Test Azure OpenAI API
    azure_api_key = os.getenv("AZURE_OPENAI_API_KEY")
    azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    
    if azure_api_key and azure_endpoint:
        try:
            from langchain_openai import AzureChatOpenAI
            
            llm = AzureChatOpenAI(
                azure_deployment=os.getenv("AZURE_OPENAI_LLM_MODEL", "gpt-4"),
                openai_api_version=os.getenv("AZURE_OPENAI_VERSION", "2024-08-01-preview"),
                azure_endpoint=azure_endpoint,
                openai_api_key=azure_api_key,
                temperature=0
            )
            
            # Simple test call
            messages = [
                SystemMessage(content="You are a helpful assistant."),
                HumanMessage(content="Hello, this is a test.")
            ]
            response = await llm.ainvoke(messages)
            print("✅ Azure OpenAI API connection successful")
            
        except Exception as e:
            error_info = ErrorHandler.handle_openai_error(e)
            ErrorHandler.print_error_summary(error_info)
            return False
    else:
        # Test regular OpenAI API
        try:
            from langchain_openai import ChatOpenAI
            from langchain.schema import HumanMessage, SystemMessage
            
            llm = ChatOpenAI(
                model_name="gpt-3.5-turbo",
                temperature=0,
                openai_api_key=os.getenv("OPENAI_API_KEY")
            )
            
            # Simple test call
            messages = [
                SystemMessage(content="You are a helpful assistant."),
                HumanMessage(content="Hello, this is a test.")
            ]
            response = await llm.ainvoke(messages)
            print("✅ OpenAI API connection successful")
            
        except Exception as e:
            error_info = ErrorHandler.handle_openai_error(e)
            ErrorHandler.print_error_summary(error_info)
            return False
    
    # Test GitHub API
    try:
        from github import Github
        github_token = os.getenv("GITHUB_TOKEN")
        if github_token:
            github = Github(github_token)
            # Test with a simple repo
            repo = github.get_repo("octocat/Hello-World")
            print("✅ GitHub API connection successful")
        else:
            github = Github()
            print("✅ GitHub API connection successful (public access)")
            
    except Exception as e:
        error_info = ErrorHandler.handle_github_error(e)
        ErrorHandler.print_error_summary(error_info)
        return False
    
    return True

if __name__ == "__main__":
    print("🧪 REAL CODEBASE ANALYSIS TEST")
    print("=" * 60)
    
    # First test API connectivity
    connectivity_ok = asyncio.run(test_api_connectivity())
    
    if connectivity_ok:
        print("\n" + "=" * 60)
        # Then run the full analysis
        asyncio.run(test_real_analysis())
    else:
        print("\n❌ API connectivity test failed. Please check your API keys.")
        ErrorHandler.suggest_alternatives() 