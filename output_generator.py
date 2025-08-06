import json
import os
from datetime import datetime
from typing import Dict, Any

class OutputGenerator:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        self._ensure_output_dir()
    
    def _ensure_output_dir(self):
        """Ensure output directory exists"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def generate_analysis_output(self, analysis_result: Dict, repo_name: str = "unknown") -> str:
        """
        Generate structured JSON output file from analysis results
        Returns the path to the generated file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{repo_name}_analysis_{timestamp}.json"
        filepath = os.path.join(self.output_dir, filename)
        
        # Create structured output
        structured_output = {
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "repository": repo_name,
                "analysis_type": "comprehensive",
                "version": "1.0.0"
            },
            "analysis_results": analysis_result
        }
        
        # Write to file
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(structured_output, f, indent=2, ensure_ascii=False)
        
        print(f"Analysis output saved to: {filepath}")
        return filepath
    
    def generate_summary_report(self, analysis_result: Dict, repo_name: str = "unknown") -> str:
        """
        Generate a human-readable summary report
        Returns the path to the generated file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{repo_name}_summary_{timestamp}.txt"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write(f"CODEBASE ANALYSIS SUMMARY\n")
            f.write(f"Repository: {repo_name}\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 80 + "\n\n")
            
            # Project Overview
            if "project_overview" in analysis_result:
                overview = analysis_result["project_overview"]
                f.write("PROJECT OVERVIEW\n")
                f.write("-" * 40 + "\n")
                f.write(f"Name: {overview.get('name', 'N/A')}\n")
                f.write(f"Description: {overview.get('description', 'N/A')}\n")
                f.write(f"Purpose: {overview.get('purpose', 'N/A')}\n")
                f.write(f"Technologies: {', '.join(overview.get('main_technologies', []))}\n")
                f.write(f"Architecture: {overview.get('architecture', 'N/A')}\n\n")
            
            # Key Components
            if "key_components" in analysis_result:
                f.write("KEY COMPONENTS\n")
                f.write("-" * 40 + "\n")
                for component in analysis_result["key_components"]:
                    f.write(f"• {component.get('name', 'N/A')} ({component.get('type', 'N/A')})\n")
                    f.write(f"  Description: {component.get('description', 'N/A')}\n")
                    f.write(f"  Responsibilities: {', '.join(component.get('responsibilities', []))}\n\n")
            
            # Methods and Functions
            if "methods_and_functions" in analysis_result:
                f.write("METHODS AND FUNCTIONS\n")
                f.write("-" * 40 + "\n")
                for method in analysis_result["methods_and_functions"][:10]:  # Show first 10
                    f.write(f"• {method.get('name', 'N/A')}\n")
                    f.write(f"  Signature: {method.get('signature', 'N/A')}\n")
                    f.write(f"  Description: {method.get('description', 'N/A')}\n")
                    f.write(f"  Complexity: {method.get('complexity', 'N/A')}\n\n")
                
                if len(analysis_result["methods_and_functions"]) > 10:
                    f.write(f"... and {len(analysis_result['methods_and_functions']) - 10} more methods\n\n")
            
            # Code Complexity
            if "code_complexity" in analysis_result:
                complexity = analysis_result["code_complexity"]
                f.write("CODE COMPLEXITY\n")
                f.write("-" * 40 + "\n")
                f.write(f"Overall Complexity: {complexity.get('overall_complexity', 'N/A')}\n")
                f.write(f"Maintainability: {complexity.get('maintainability', 'N/A')}\n")
                f.write(f"Technical Debt: {complexity.get('technical_debt', 'N/A')}\n")
                f.write(f"Complexity Factors: {', '.join(complexity.get('complexity_factors', []))}\n\n")
            
            # Notable Aspects
            if "notable_aspects" in analysis_result:
                f.write("NOTABLE ASPECTS\n")
                f.write("-" * 40 + "\n")
                for aspect in analysis_result["notable_aspects"]:
                    f.write(f"• {aspect.get('aspect', 'N/A')}\n")
                    f.write(f"  Impact: {aspect.get('impact', 'N/A')}\n")
                    f.write(f"  Details: {aspect.get('details', 'N/A')}\n\n")
            
            # Recommendations
            if "recommendations" in analysis_result:
                f.write("RECOMMENDATIONS\n")
                f.write("-" * 40 + "\n")
                for rec in analysis_result["recommendations"]:
                    f.write(f"• [{rec.get('priority', 'N/A')}] {rec.get('category', 'N/A')}\n")
                    f.write(f"  {rec.get('recommendation', 'N/A')}\n\n")
        
        print(f"Summary report saved to: {filepath}")
        return filepath
    
    def generate_methods_report(self, analysis_result: Dict, repo_name: str = "unknown") -> str:
        """
        Generate a detailed methods report
        Returns the path to the generated file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{repo_name}_methods_{timestamp}.json"
        filepath = os.path.join(self.output_dir, filename)
        
        methods_output = {
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "repository": repo_name,
                "analysis_type": "methods",
                "version": "1.0.0"
            },
            "methods_analysis": analysis_result
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(methods_output, f, indent=2, ensure_ascii=False)
        
        print(f"Methods report saved to: {filepath}")
        return filepath 