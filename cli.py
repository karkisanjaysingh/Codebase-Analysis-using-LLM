#!/usr/bin/env python3
"""
Command Line Interface for Codebase Analysis using LLM
"""

import asyncio
import argparse
import json
import os
from dotenv import load_dotenv
from github_fetcher import GitHubFetcher
from codebase_analyzer import CodebaseAnalyzer
from output_generator import OutputGenerator

# Load environment variables
load_dotenv()

async def main():
    parser = argparse.ArgumentParser(
        description="Analyze a GitHub repository using LLM",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py --repo https://github.com/janjakovacevic/SakilaProject
  python cli.py --repo https://github.com/user/repo --type methods
  python cli.py --repo https://github.com/user/repo --output-dir ./results
        """
    )
    
    parser.add_argument(
        "--repo", 
        default="https://github.com/janjakovacevic/SakilaProject",
        help="GitHub repository URL to analyze"
    )
    
    parser.add_argument(
        "--type", 
        choices=["comprehensive", "methods", "overview"],
        default="comprehensive",
        help="Type of analysis to perform"
    )
    
    parser.add_argument(
        "--output-dir", 
        default="output",
        help="Directory to save output files"
    )
    
    parser.add_argument(
        "--save-json", 
        action="store_true",
        help="Save detailed JSON output"
    )
    
    parser.add_argument(
        "--save-summary", 
        action="store_true",
        help="Save human-readable summary"
    )
    
    parser.add_argument(
        "--verbose", 
        action="store_true",
        help="Enable verbose output"
    )
    
    args = parser.parse_args()
    
    # Check for required environment variables
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY environment variable is required")
        print("Please set your OpenAI API key:")
        print("export OPENAI_API_KEY=your_api_key_here")
        return
    
    print("🚀 Starting Codebase Analysis...")
    print(f"Repository: {args.repo}")
    print(f"Analysis Type: {args.type}")
    print(f"Output Directory: {args.output_dir}")
    print("-" * 50)
    
    try:
        # Initialize components
        github_fetcher = GitHubFetcher()
        analyzer = CodebaseAnalyzer()
        output_generator = OutputGenerator(args.output_dir)
        
        # Fetch repository
        print("📥 Fetching repository content...")
        repo_data = await github_fetcher.fetch_repository(args.repo)
        
        if not repo_data:
            print("❌ Failed to fetch repository content")
            return
        
        repo_name = repo_data.get('name', 'unknown')
        print(f"✅ Repository '{repo_name}' fetched successfully")
        print(f"📁 Found {len(repo_data.get('files', []))} files")
        
        # Analyze codebase
        print("🔍 Analyzing codebase with LLM...")
        analysis_response = await analyzer.analyze_codebase(
            repo_data, 
            analysis_type=args.type
        )
        
        if not analysis_response.success:
            print(f"❌ Analysis failed: {analysis_response.error}")
            return
        
        print("✅ Analysis completed successfully")
        
        # Extract data from AnalysisResponse object
        analysis_result = analysis_response.data.dict() if analysis_response.data else {}
        
        # Generate outputs
        outputs = []
        
        if args.save_json or args.type == "methods":
            json_file = output_generator.generate_analysis_output(
                analysis_result, repo_name
            )
            outputs.append(json_file)
        
        if args.save_summary or args.type == "comprehensive":
            summary_file = output_generator.generate_summary_report(
                analysis_result, repo_name
            )
            outputs.append(summary_file)
        
        if args.type == "methods":
            methods_file = output_generator.generate_methods_report(
                analysis_result, repo_name
            )
            outputs.append(methods_file)
        
        # Print summary
        print("\n" + "=" * 50)
        print("📊 ANALYSIS SUMMARY")
        print("=" * 50)
        
        if "project_overview" in analysis_result:
            overview = analysis_result["project_overview"]
            print(f"Project: {overview.get('name', 'N/A')}")
            print(f"Description: {overview.get('description', 'N/A')}")
            print(f"Technologies: {', '.join(overview.get('main_technologies', []))}")
        
        if "methods_and_functions" in analysis_result:
            methods_count = len(analysis_result["methods_and_functions"])
            print(f"Methods Found: {methods_count}")
        
        if "code_complexity" in analysis_result:
            complexity = analysis_result["code_complexity"]
            print(f"Overall Complexity: {complexity.get('overall_complexity', 'N/A')}")
            print(f"Maintainability: {complexity.get('maintainability', 'N/A')}")
        
        print(f"\n📄 Output files generated:")
        for output_file in outputs:
            print(f"  • {output_file}")
        
        print("\n✅ Analysis completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        if args.verbose:
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main()) 