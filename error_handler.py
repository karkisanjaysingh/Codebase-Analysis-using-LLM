import os
import sys
from typing import Dict, Any, Optional
from enum import Enum

class ErrorType(Enum):
    """Enumeration of error types"""
    API_QUOTA_EXCEEDED = "api_quota_exceeded"
    API_KEY_MISSING = "api_key_missing"
    API_KEY_INVALID = "api_key_invalid"
    NETWORK_ERROR = "network_error"
    RATE_LIMIT = "rate_limit"
    REPOSITORY_NOT_FOUND = "repository_not_found"
    ANALYSIS_FAILED = "analysis_failed"
    AZURE_CONFIG_ERROR = "azure_config_error"
    UNKNOWN_ERROR = "unknown_error"

class ErrorHandler:
    """Comprehensive error handling for the codebase analysis tool"""
    
    @staticmethod
    def handle_openai_error(error: Exception) -> Dict[str, Any]:
        """Handle OpenAI API specific errors"""
        error_message = str(error).lower()
        
        if "quota" in error_message or "insufficient_quota" in error_message:
            return {
                "type": ErrorType.API_QUOTA_EXCEEDED,
                "message": "OpenAI API quota exceeded. Please check your billing and plan details.",
                "solutions": [
                    "Check your OpenAI billing at: https://platform.openai.com/account/billing",
                    "Upgrade your plan if needed",
                    "Use the mock analysis mode for testing: python test_analysis.py"
                ],
                "user_friendly": "❌ Your OpenAI account has exceeded its usage quota. Please check your billing settings."
            }
        
        elif "invalid_api_key" in error_message or "authentication" in error_message:
            return {
                "type": ErrorType.API_KEY_INVALID,
                "message": "Invalid OpenAI API key provided.",
                "solutions": [
                    "Verify your API key at: https://platform.openai.com/api-keys",
                    "Make sure the key is correctly set in your .env file",
                    "Check that the key has the necessary permissions"
                ],
                "user_friendly": "❌ Invalid OpenAI API key. Please check your API key in the .env file."
            }
        
        elif "rate_limit" in error_message:
            return {
                "type": ErrorType.RATE_LIMIT,
                "message": "OpenAI API rate limit exceeded.",
                "solutions": [
                    "Wait a few minutes before trying again",
                    "Consider upgrading your OpenAI plan",
                    "Use the mock analysis mode for testing"
                ],
                "user_friendly": "⏳ Rate limit exceeded. Please wait a few minutes and try again."
            }
        
        elif "azure" in error_message or "endpoint" in error_message:
            return {
                "type": ErrorType.AZURE_CONFIG_ERROR,
                "message": "Azure OpenAI configuration error.",
                "solutions": [
                    "Check your AZURE_OPENAI_ENDPOINT in .env file",
                    "Verify your AZURE_OPENAI_API_KEY",
                    "Ensure AZURE_OPENAI_LLM_MODEL is set correctly",
                    "Check AZURE_OPENAI_VERSION is valid"
                ],
                "user_friendly": "❌ Azure OpenAI configuration error. Please check your Azure settings."
            }
        
        else:
            return {
                "type": ErrorType.UNKNOWN_ERROR,
                "message": f"OpenAI API error: {str(error)}",
                "solutions": [
                    "Check your internet connection",
                    "Verify your API key",
                    "Try again in a few minutes"
                ],
                "user_friendly": f"❌ OpenAI API error: {str(error)}"
            }
    
    @staticmethod
    def handle_github_error(error: Exception) -> Dict[str, Any]:
        """Handle GitHub API specific errors"""
        error_message = str(error).lower()
        
        if "not found" in error_message or "404" in error_message:
            return {
                "type": ErrorType.REPOSITORY_NOT_FOUND,
                "message": "Repository not found or inaccessible.",
                "solutions": [
                    "Check the repository URL is correct",
                    "Ensure the repository is public or you have access",
                    "Verify your GitHub token if accessing private repos"
                ],
                "user_friendly": "❌ Repository not found. Please check the URL and access permissions."
            }
        
        elif "rate limit" in error_message:
            return {
                "type": ErrorType.RATE_LIMIT,
                "message": "GitHub API rate limit exceeded.",
                "solutions": [
                    "Wait for rate limit to reset",
                    "Add a GitHub token to your .env file for higher limits",
                    "Use the mock analysis mode for testing"
                ],
                "user_friendly": "⏳ GitHub rate limit exceeded. Please wait or add a GitHub token."
            }
        
        elif "authentication" in error_message:
            return {
                "type": ErrorType.API_KEY_INVALID,
                "message": "Invalid GitHub token provided.",
                "solutions": [
                    "Check your GitHub token at: https://github.com/settings/tokens",
                    "Ensure the token has the necessary permissions",
                    "Remove the token to use public access only"
                ],
                "user_friendly": "❌ Invalid GitHub token. Please check your token in the .env file."
            }
        
        else:
            return {
                "type": ErrorType.UNKNOWN_ERROR,
                "message": f"GitHub API error: {str(error)}",
                "solutions": [
                    "Check your internet connection",
                    "Verify your GitHub token",
                    "Try again in a few minutes"
                ],
                "user_friendly": f"❌ GitHub API error: {str(error)}"
            }
    
    @staticmethod
    def handle_network_error(error: Exception) -> Dict[str, Any]:
        """Handle network-related errors"""
        return {
            "type": ErrorType.NETWORK_ERROR,
            "message": f"Network error: {str(error)}",
            "solutions": [
                "Check your internet connection",
                "Verify your firewall settings",
                "Try again in a few minutes"
            ],
            "user_friendly": "🌐 Network error. Please check your internet connection."
        }
    
    @staticmethod
    def handle_analysis_error(error: Exception) -> Dict[str, Any]:
        """Handle analysis-specific errors"""
        return {
            "type": ErrorType.ANALYSIS_FAILED,
            "message": f"Analysis failed: {str(error)}",
            "solutions": [
                "Check the repository content is accessible",
                "Try a different analysis type",
                "Use the mock analysis mode for testing"
            ],
            "user_friendly": "🔍 Analysis failed. Please check the repository and try again."
        }
    
    @staticmethod
    def print_error_summary(error_info: Dict[str, Any]):
        """Print a user-friendly error summary"""
        print("\n" + "=" * 60)
        print("🚨 ERROR ENCOUNTERED")
        print("=" * 60)
        print(f"{error_info['user_friendly']}")
        print(f"\n📋 Details: {error_info['message']}")
        
        if 'solutions' in error_info:
            print(f"\n💡 Solutions:")
            for i, solution in enumerate(error_info['solutions'], 1):
                print(f"   {i}. {solution}")
        
        print("\n" + "=" * 60)
    
    @staticmethod
    def check_environment_setup() -> Dict[str, Any]:
        """Check if the environment is properly set up"""
        issues = []
        warnings = []
        
        # Check Azure OpenAI configuration
        azure_api_key = os.getenv("AZURE_OPENAI_API_KEY")
        azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        azure_model = os.getenv("AZURE_OPENAI_LLM_MODEL")
        azure_version = os.getenv("AZURE_OPENAI_VERSION")
        
        # Check OpenAI API key
        openai_api_key = os.getenv("OPENAI_API_KEY")
        
        if azure_api_key and azure_endpoint:
            # Azure OpenAI is configured
            if not azure_model:
                warnings.append("AZURE_OPENAI_LLM_MODEL not set - using default 'gpt-4'")
            if not azure_version:
                warnings.append("AZURE_OPENAI_VERSION not set - using default '2024-08-01-preview'")
        elif openai_api_key:
            # Regular OpenAI is configured
            if len(openai_api_key) < 20:
                issues.append("OPENAI_API_KEY appears to be invalid (too short)")
        else:
            # No API key configured
            issues.append("No API key configured - need either AZURE_OPENAI_API_KEY or OPENAI_API_KEY")
        
        # Check GitHub token (optional)
        github_token = os.getenv("GITHUB_TOKEN")
        if not github_token:
            warnings.append("GITHUB_TOKEN not set - will use public access only")
        
        # Check .env file
        if not os.path.exists(".env"):
            warnings.append(".env file not found - using system environment variables")
        
        return {
            "issues": issues,
            "warnings": warnings,
            "has_issues": len(issues) > 0,
            "has_warnings": len(warnings) > 0
        }
    
    @staticmethod
    def print_environment_status():
        """Print environment setup status"""
        status = ErrorHandler.check_environment_setup()
        
        print("\n🔧 ENVIRONMENT CHECK")
        print("-" * 40)
        
        # Check which API is configured
        azure_api_key = os.getenv("AZURE_OPENAI_API_KEY")
        azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        openai_api_key = os.getenv("OPENAI_API_KEY")
        
        if azure_api_key and azure_endpoint:
            print("✅ Azure OpenAI configured")
            print(f"   Endpoint: {azure_endpoint}")
            print(f"   Model: {os.getenv('AZURE_OPENAI_LLM_MODEL', 'gpt-4')}")
        elif openai_api_key:
            print("✅ OpenAI API configured")
        else:
            print("❌ No API configuration found")
        
        if status["has_issues"]:
            print("\n❌ Issues found:")
            for issue in status["issues"]:
                print(f"   • {issue}")
        
        if status["has_warnings"]:
            print("\n⚠️  Warnings:")
            for warning in status["warnings"]:
                print(f"   • {warning}")
        
        if not status["has_issues"] and not status["has_warnings"]:
            print("\n✅ Environment setup looks good!")
        
        print("-" * 40)
        
        return not status["has_issues"]
    
    @staticmethod
    def suggest_alternatives():
        """Suggest alternative approaches when API is unavailable"""
        print("\n🔄 ALTERNATIVE OPTIONS")
        print("-" * 40)
        print("Since the API is unavailable, you can:")
        print("1. Run mock analysis: python test_analysis.py")
        print("2. Start the FastAPI server: python main.py")
        print("3. Use the CLI with mock data: python cli.py --help")
        print("4. Check the generated test outputs in test_output/")
        print("-" * 40) 