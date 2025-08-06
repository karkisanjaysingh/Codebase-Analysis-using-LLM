#!/usr/bin/env python3
"""
Comprehensive test suite for codebase analysis tool
Tests all components without making actual API calls
"""

import os
import json
import asyncio
from datetime import datetime
from dotenv import load_dotenv
import sys
from pathlib import Path

# Add current directory to path for imports
sys.path.append(str(Path(__file__).parent))

# Mock data for testing
MOCK_REPO_DATA = {
    "name": "SakilaProject",
    "description": "Web app front end for the Sakila film database",
    "language": "Java",
    "stars": 1,
    "forks": 1,
    "readme": "# SakilaProject\n\nA Spring Boot web application for film rental management.",
    "files": [
        {
            "name": "pom.xml",
            "path": "pom.xml",
            "size": 1024,
            "content": """<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0">
    <modelVersion>4.0.0</modelVersion>
    <groupId>com.example</groupId>
    <artifactId>sakila-project</artifactId>
    <version>1.0.0</version>
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>2.7.0</version>
    </parent>
    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-thymeleaf</artifactId>
        </dependency>
    </dependencies>
</project>"""
        },
        {
            "name": "FilmController.java",
            "path": "src/main/java/com/example/FilmController.java",
            "size": 2048,
            "content": """package com.example;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.*;

@Controller
public class FilmController {
    
    @GetMapping("/films")
    public String getAllFilms() {
        return "films";
    }
    
    @GetMapping("/films/{id}")
    public String getFilmById(@PathVariable Long id) {
        return "film-details";
    }
    
    @PostMapping("/films/rent")
    public String rentFilm(@RequestParam Long filmId, @RequestParam Long customerId) {
        return "rental-success";
    }
}"""
        },
        {
            "name": "README.md",
            "path": "README.md",
            "size": 512,
            "content": """# SakilaProject

A Spring Boot web application for film rental management.

## Features
- Browse films
- View film details
- Rent films
- Customer management

## Technologies
- Spring Boot
- Thymeleaf
- MySQL
- Maven"""
        }
    ]
}

def test_imports():
    """Test all imports work correctly"""
    print("🔍 Testing imports...")
    
    try:
        from models import (
            ComprehensiveAnalysis, MethodsAnalysis, OverviewAnalysis,
            AnalysisResponse, LLMResponse, ComplexityLevel, MaintainabilityLevel,
            TechnicalDebtLevel, PriorityLevel, ImpactType,
            ProjectOverview, KeyComponent, MethodFunction, CodeComplexity,
            NotableAspect, Recommendation, MethodStatistics
        )
        print("✅ All model imports successful")
        
        from github_fetcher import GitHubFetcher
        print("✅ GitHubFetcher import successful")
        
        from output_generator import OutputGenerator
        print("✅ OutputGenerator import successful")
        
        from error_handler import ErrorHandler
        print("✅ ErrorHandler import successful")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_pydantic_models():
    """Test Pydantic model validation"""
    print("\n🔍 Testing Pydantic models...")
    
    try:
        from models import (
            ProjectOverview, KeyComponent, MethodFunction, CodeComplexity,
            NotableAspect, Recommendation, ComprehensiveAnalysis
        )
        
        # Test ProjectOverview
        overview = ProjectOverview(
            name="Test Project",
            description="A test project",
            main_technologies=["Java", "Spring Boot"],
            architecture="MVC",
            purpose="Testing"
        )
        print("✅ ProjectOverview validation successful")
        
        # Test KeyComponent
        component = KeyComponent(
            name="TestController",
            type="Controller",
            description="A test controller",
            responsibilities=["Handle requests", "Process data"]
        )
        print("✅ KeyComponent validation successful")
        
        # Test MethodFunction
        method = MethodFunction(
            name="testMethod",
            signature="public String testMethod()",
            description="A test method",
            parameters=[],
            return_type="String",
            complexity="Simple"
        )
        print("✅ MethodFunction validation successful")
        
        # Test CodeComplexity
        complexity = CodeComplexity(
            overall_complexity="Medium",
            complexity_factors=["Database relationships", "Business logic"],
            maintainability="Good",
            technical_debt="Low"
        )
        print("✅ CodeComplexity validation successful")
        
        # Test NotableAspect
        aspect = NotableAspect(
            aspect="Well-structured code",
            impact="Positive",
            details="Clean architecture"
        )
        print("✅ NotableAspect validation successful")
        
        # Test Recommendation
        rec = Recommendation(
            category="Code Quality",
            recommendation="Add unit tests",
            priority="High"
        )
        print("✅ Recommendation validation successful")
        
        # Test ComprehensiveAnalysis
        analysis = ComprehensiveAnalysis(
            project_overview=overview,
            key_components=[component],
            methods_and_functions=[method],
            code_complexity=complexity,
            notable_aspects=[aspect],
            recommendations=[rec]
        )
        print("✅ ComprehensiveAnalysis validation successful")
        
        # Test model serialization
        analysis_dict = analysis.model_dump()
        print("✅ Model serialization successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Pydantic model error: {e}")
        return False

def test_environment_configuration():
    """Test environment configuration"""
    print("\n🔍 Testing environment configuration...")
    
    try:
        from error_handler import ErrorHandler
        
        # Test environment check
        status = ErrorHandler.check_environment_setup()
        print(f"✅ Environment check completed: {status}")
        
        # Test environment status printing
        ErrorHandler.print_environment_status()
        print("✅ Environment status printing successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Environment configuration error: {e}")
        return False

def test_github_fetcher():
    """Test GitHub fetcher without making API calls"""
    print("\n🔍 Testing GitHub fetcher...")
    
    try:
        from github_fetcher import GitHubFetcher
        
        fetcher = GitHubFetcher()
        
        # Test URL parsing
        test_url = "https://github.com/janjakovacevic/SakilaProject"
        owner, repo_name = fetcher._extract_repo_info(test_url)
        assert owner == "janjakovacevic"
        assert repo_name == "SakilaProject"
        print("✅ URL parsing successful")
        
        # Test file content extraction
        mock_content = {
            "name": "test.java",
            "path": "src/test.java",
            "size": 100,
            "type": "file",
            "content": "dGVzdCBjb250ZW50",  # base64 encoded "test content"
            "sha": "abc123"
        }
        
        file_data = fetcher._get_file_content(mock_content)
        assert file_data is not None
        assert file_data["name"] == "test.java"
        print("✅ File content extraction successful")
        
        return True
        
    except Exception as e:
        print(f"❌ GitHub fetcher error: {e}")
        return False

def test_output_generator():
    """Test output generator with mock data"""
    print("\n🔍 Testing output generator...")
    
    try:
        from output_generator import OutputGenerator
        from models import ComprehensiveAnalysis, ProjectOverview, KeyComponent, MethodFunction, CodeComplexity, NotableAspect, Recommendation
        
        output_gen = OutputGenerator("test_output")
        
        # Create mock analysis data
        overview = ProjectOverview(
            name="Test Project",
            description="A test project",
            main_technologies=["Java", "Spring Boot"],
            architecture="MVC",
            purpose="Testing"
        )
        
        component = KeyComponent(
            name="TestController",
            type="Controller",
            description="A test controller",
            responsibilities=["Handle requests", "Process data"]
        )
        
        method = MethodFunction(
            name="testMethod",
            signature="public String testMethod()",
            description="A test method",
            parameters=[],
            return_type="String",
            complexity="Simple"
        )
        
        complexity = CodeComplexity(
            overall_complexity="Medium",
            complexity_factors=["Database relationships"],
            maintainability="Good",
            technical_debt="Low"
        )
        
        aspect = NotableAspect(
            aspect="Well-structured code",
            impact="Positive",
            details="Clean architecture"
        )
        
        rec = Recommendation(
            category="Code Quality",
            recommendation="Add unit tests",
            priority="High"
        )
        
        analysis = ComprehensiveAnalysis(
            project_overview=overview,
            key_components=[component],
            methods_and_functions=[method],
            code_complexity=complexity,
            notable_aspects=[aspect],
            recommendations=[rec]
        )
        
        # Test JSON output generation
        json_file = output_gen.generate_analysis_output(analysis.model_dump(), "TestProject")
        assert os.path.exists(json_file)
        print("✅ JSON output generation successful")
        
        # Test summary report generation
        summary_file = output_gen.generate_summary_report(analysis.model_dump(), "TestProject")
        assert os.path.exists(summary_file)
        print("✅ Summary report generation successful")
        
        # Clean up test files
        os.remove(json_file)
        os.remove(summary_file)
        print("✅ Test file cleanup successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Output generator error: {e}")
        return False

def test_codebase_analyzer_structure():
    """Test codebase analyzer structure without making API calls"""
    print("\n🔍 Testing codebase analyzer structure...")
    
    try:
        from codebase_analyzer import CodebaseAnalyzer
        
        # Test initialization (should fail without API keys, which is expected)
        try:
            analyzer = CodebaseAnalyzer()
            print("❌ Analyzer should not initialize without API keys")
            return False
        except ValueError as e:
            print("✅ Analyzer correctly requires API keys")
        
        # Test content preparation
        analyzer = CodebaseAnalyzer.__new__(CodebaseAnalyzer)
        analyzer.tokenizer = None  # Mock tokenizer
        
        summary = analyzer._prepare_code_summary(MOCK_REPO_DATA)
        assert "SakilaProject" in summary
        assert "Spring Boot" in summary
        print("✅ Content preparation successful")
        
        # Test chunking logic
        test_content = "line1\nline2\nline3\n" * 1000  # Create large content
        chunks = analyzer._chunk_content(test_content, max_tokens=100)
        assert len(chunks) > 1
        print("✅ Content chunking successful")
        
        # Test prompt creation
        comprehensive_prompt = analyzer._create_comprehensive_prompt()
        assert "expert code analyst" in comprehensive_prompt
        print("✅ Prompt creation successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Codebase analyzer structure error: {e}")
        return False

def test_error_handling():
    """Test error handling functionality"""
    print("\n🔍 Testing error handling...")
    
    try:
        from error_handler import ErrorHandler
        
        # Test OpenAI error handling
        mock_error = Exception("insufficient_quota")
        error_info = ErrorHandler.handle_openai_error(mock_error)
        assert error_info["type"].value == "api_quota_exceeded"
        print("✅ OpenAI error handling successful")
        
        # Test GitHub error handling
        mock_github_error = Exception("not found")
        github_error_info = ErrorHandler.handle_github_error(mock_github_error)
        assert github_error_info["type"].value == "repository_not_found"
        print("✅ GitHub error handling successful")
        
        # Test error summary printing
        ErrorHandler.print_error_summary(error_info)
        print("✅ Error summary printing successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Error handling error: {e}")
        return False

def test_prompt_validation():
    """Test prompt structure and validation"""
    print("\n🔍 Testing prompt validation...")
    
    try:
        from codebase_analyzer import CodebaseAnalyzer
        from models import ComprehensiveAnalysis, MethodsAnalysis, OverviewAnalysis
        from langchain.output_parsers import PydanticOutputParser
        
        # Test parser initialization
        comprehensive_parser = PydanticOutputParser(pydantic_object=ComprehensiveAnalysis)
        methods_parser = PydanticOutputParser(pydantic_object=MethodsAnalysis)
        overview_parser = PydanticOutputParser(pydantic_object=OverviewAnalysis)
        print("✅ Parser initialization successful")
        
        # Test format instructions
        comprehensive_instructions = comprehensive_parser.get_format_instructions()
        methods_instructions = methods_parser.get_format_instructions()
        overview_instructions = overview_parser.get_format_instructions()
        
        assert "project_overview" in comprehensive_instructions
        assert "methods_and_functions" in methods_instructions
        assert "project_overview" in overview_instructions
        print("✅ Format instructions generation successful")
        
        # Test prompt structure
        analyzer = CodebaseAnalyzer.__new__(CodebaseAnalyzer)
        analyzer.comprehensive_parser = comprehensive_parser
        analyzer.methods_parser = methods_parser
        analyzer.overview_parser = overview_parser
        
        comprehensive_prompt = analyzer._create_comprehensive_prompt()
        methods_prompt = analyzer._create_methods_prompt()
        overview_prompt = analyzer._create_overview_prompt()
        
        assert "expert code analyst" in comprehensive_prompt
        assert "extract method" in methods_prompt
        assert "high-level overview" in overview_prompt
        print("✅ Prompt structure validation successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Prompt validation error: {e}")
        return False

def test_fastapi_integration():
    """Test FastAPI integration structure"""
    print("\n🔍 Testing FastAPI integration...")
    
    try:
        from main import app
        from pydantic import BaseModel
        
        # Test that FastAPI app is created
        assert app is not None
        print("✅ FastAPI app creation successful")
        
        # Test that routes are defined
        routes = [route.path for route in app.routes]
        assert "/" in routes
        assert "/health" in routes
        assert "/analyze" in routes
        print("✅ FastAPI routes defined")
        
        return True
        
    except Exception as e:
        print(f"❌ FastAPI integration error: {e}")
        return False

def test_cli_structure():
    """Test CLI structure"""
    print("\n🔍 Testing CLI structure...")
    
    try:
        import cli
        
        # Test that CLI module can be imported
        assert cli is not None
        print("✅ CLI module import successful")
        
        return True
        
    except Exception as e:
        print(f"❌ CLI structure error: {e}")
        return False

def run_comprehensive_tests():
    """Run all comprehensive tests"""
    print("🧪 COMPREHENSIVE TEST SUITE")
    print("=" * 60)
    print("Testing all components without making API calls...")
    print("=" * 60)
    
    tests = [
        ("Import Tests", test_imports),
        ("Pydantic Model Tests", test_pydantic_models),
        ("Environment Configuration Tests", test_environment_configuration),
        ("GitHub Fetcher Tests", test_github_fetcher),
        ("Output Generator Tests", test_output_generator),
        ("Codebase Analyzer Structure Tests", test_codebase_analyzer_structure),
        ("Error Handling Tests", test_error_handling),
        ("Prompt Validation Tests", test_prompt_validation),
        ("FastAPI Integration Tests", test_fastapi_integration),
        ("CLI Structure Tests", test_cli_structure)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 Running: {test_name}")
        try:
            if test_func():
                print(f"✅ {test_name} PASSED")
                passed += 1
            else:
                print(f"❌ {test_name} FAILED")
        except Exception as e:
            print(f"❌ {test_name} ERROR: {e}")
    
    print("\n" + "=" * 60)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 60)
    print(f"✅ Passed: {passed}/{total}")
    print(f"❌ Failed: {total - passed}/{total}")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ Your codebase analysis tool is ready for use!")
        print("\n📋 Next steps:")
        print("1. Set up your API keys in .env file")
        print("2. Run: python real_test.py")
        print("3. Or start the server: python main.py")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please fix the issues before using the tool.")
    
    return passed == total

if __name__ == "__main__":
    # Load environment variables for testing
    load_dotenv()
    
    # Run comprehensive tests
    success = run_comprehensive_tests()
    
    if success:
        print("\n🚀 Ready to use with your API keys!")
    else:
        print("\n🔧 Please fix the failing tests before proceeding.") 