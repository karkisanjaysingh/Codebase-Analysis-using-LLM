#!/usr/bin/env python3
"""
Test script for codebase analysis functionality
This script demonstrates the analysis capabilities with mock data
"""

import json
import os
from datetime import datetime

def create_mock_analysis_result():
    """Create a mock analysis result for demonstration"""
    return {
        "project_overview": {
            "name": "SakilaProject",
            "description": "Web app front end for the Sakila film database",
            "main_technologies": ["Spring Boot", "Thymeleaf", "MySQL", "Java", "Maven"],
            "architecture": "MVC pattern with Spring Boot framework",
            "purpose": "Film rental business management system with user authentication and film browsing capabilities"
        },
        "key_components": [
            {
                "name": "FilmController",
                "type": "Controller",
                "description": "Handles HTTP requests related to film operations",
                "responsibilities": ["Browse films", "Film details", "Search functionality", "Rental operations"]
            },
            {
                "name": "ActorController", 
                "type": "Controller",
                "description": "Manages actor-related operations and queries",
                "responsibilities": ["Browse actors", "Actor details", "Film associations"]
            },
            {
                "name": "CustomerService",
                "type": "Service",
                "description": "Business logic for customer operations",
                "responsibilities": ["Customer authentication", "Rental history", "Account management"]
            },
            {
                "name": "FilmService",
                "type": "Service", 
                "description": "Core business logic for film operations",
                "responsibilities": ["Film retrieval", "Inventory management", "Search functionality"]
            }
        ],
        "methods_and_functions": [
            {
                "name": "getAllFilms",
                "signature": "public List<Film> getAllFilms()",
                "description": "Retrieves all available films from the database",
                "parameters": [],
                "return_type": "List<Film>",
                "complexity": "Simple"
            },
            {
                "name": "searchFilmsByTitle",
                "signature": "public List<Film> searchFilmsByTitle(String title)",
                "description": "Searches for films by title using partial matching",
                "parameters": ["String title"],
                "return_type": "List<Film>",
                "complexity": "Medium"
            },
            {
                "name": "getFilmById",
                "signature": "public Film getFilmById(Long id)",
                "description": "Retrieves a specific film by its unique identifier",
                "parameters": ["Long id"],
                "return_type": "Film",
                "complexity": "Simple"
            },
            {
                "name": "rentFilm",
                "signature": "public Rental rentFilm(Long filmId, Long customerId)",
                "description": "Processes film rental for a customer",
                "parameters": ["Long filmId", "Long customerId"],
                "return_type": "Rental",
                "complexity": "Complex"
            },
            {
                "name": "getCustomerRentals",
                "signature": "public List<Rental> getCustomerRentals(Long customerId)",
                "description": "Retrieves rental history for a specific customer",
                "parameters": ["Long customerId"],
                "return_type": "List<Rental>",
                "complexity": "Medium"
            }
        ],
        "code_complexity": {
            "overall_complexity": "Medium",
            "complexity_factors": [
                "Database relationships between films, actors, and rentals",
                "User authentication and authorization logic",
                "Search and filtering functionality",
                "Rental business logic with inventory management"
            ],
            "maintainability": "Good",
            "technical_debt": "Low"
        },
        "notable_aspects": [
            {
                "aspect": "Well-structured MVC architecture",
                "impact": "Positive",
                "details": "Clear separation of concerns with controllers, services, and models"
            },
            {
                "aspect": "Comprehensive film rental business logic",
                "impact": "Positive", 
                "details": "Handles complex rental operations with inventory tracking"
            },
            {
                "aspect": "User role-based access control",
                "impact": "Positive",
                "details": "Different access levels for visitors, customers, and owners"
            },
            {
                "aspect": "Database-driven content management",
                "impact": "Positive",
                "details": "Uses Sakila database for realistic film rental data"
            }
        ],
        "recommendations": [
            {
                "category": "Code Quality",
                "recommendation": "Add comprehensive unit tests for business logic",
                "priority": "High"
            },
            {
                "category": "Security",
                "recommendation": "Implement input validation and sanitization",
                "priority": "High"
            },
            {
                "category": "Performance",
                "recommendation": "Add caching for frequently accessed film data",
                "priority": "Medium"
            },
            {
                "category": "User Experience",
                "recommendation": "Implement pagination for large film lists",
                "priority": "Medium"
            },
            {
                "category": "Documentation",
                "recommendation": "Add API documentation using Swagger/OpenAPI",
                "priority": "Low"
            }
        ]
    }

def generate_test_outputs():
    """Generate test output files to demonstrate the tool's capabilities"""
    
    # Create output directory
    output_dir = "test_output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Create mock analysis result
    analysis_result = create_mock_analysis_result()
    
    # Generate JSON output
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # 1. Structured JSON Output
    json_output = {
        "metadata": {
            "generated_at": datetime.now().isoformat(),
            "repository": "SakilaProject",
            "analysis_type": "comprehensive",
            "version": "1.0.0"
        },
        "analysis_results": analysis_result
    }
    
    json_file = os.path.join(output_dir, f"SakilaProject_analysis_{timestamp}.json")
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(json_output, f, indent=2, ensure_ascii=False)
    
    # 2. Human-readable Summary
    summary_file = os.path.join(output_dir, f"SakilaProject_summary_{timestamp}.txt")
    with open(summary_file, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("CODEBASE ANALYSIS SUMMARY\n")
        f.write("Repository: SakilaProject\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 80 + "\n\n")
        
        # Project Overview
        overview = analysis_result["project_overview"]
        f.write("PROJECT OVERVIEW\n")
        f.write("-" * 40 + "\n")
        f.write(f"Name: {overview['name']}\n")
        f.write(f"Description: {overview['description']}\n")
        f.write(f"Purpose: {overview['purpose']}\n")
        f.write(f"Technologies: {', '.join(overview['main_technologies'])}\n")
        f.write(f"Architecture: {overview['architecture']}\n\n")
        
        # Key Components
        f.write("KEY COMPONENTS\n")
        f.write("-" * 40 + "\n")
        for component in analysis_result["key_components"]:
            f.write(f"• {component['name']} ({component['type']})\n")
            f.write(f"  Description: {component['description']}\n")
            f.write(f"  Responsibilities: {', '.join(component['responsibilities'])}\n\n")
        
        # Methods and Functions
        f.write("METHODS AND FUNCTIONS\n")
        f.write("-" * 40 + "\n")
        for method in analysis_result["methods_and_functions"]:
            f.write(f"• {method['name']}\n")
            f.write(f"  Signature: {method['signature']}\n")
            f.write(f"  Description: {method['description']}\n")
            f.write(f"  Complexity: {method['complexity']}\n\n")
        
        # Code Complexity
        complexity = analysis_result["code_complexity"]
        f.write("CODE COMPLEXITY\n")
        f.write("-" * 40 + "\n")
        f.write(f"Overall Complexity: {complexity['overall_complexity']}\n")
        f.write(f"Maintainability: {complexity['maintainability']}\n")
        f.write(f"Technical Debt: {complexity['technical_debt']}\n")
        f.write(f"Complexity Factors: {', '.join(complexity['complexity_factors'])}\n\n")
        
        # Notable Aspects
        f.write("NOTABLE ASPECTS\n")
        f.write("-" * 40 + "\n")
        for aspect in analysis_result["notable_aspects"]:
            f.write(f"• {aspect['aspect']}\n")
            f.write(f"  Impact: {aspect['impact']}\n")
            f.write(f"  Details: {aspect['details']}\n\n")
        
        # Recommendations
        f.write("RECOMMENDATIONS\n")
        f.write("-" * 40 + "\n")
        for rec in analysis_result["recommendations"]:
            f.write(f"• [{rec['priority']}] {rec['category']}\n")
            f.write(f"  {rec['recommendation']}\n\n")
    
    print("✅ Test outputs generated successfully!")
    print(f"📄 JSON output: {json_file}")
    print(f"📄 Summary report: {summary_file}")
    print("\n📊 Analysis Summary:")
    print(f"• Project: {overview['name']}")
    print(f"• Technologies: {', '.join(overview['main_technologies'])}")
    print(f"• Methods found: {len(analysis_result['methods_and_functions'])}")
    print(f"• Overall complexity: {complexity['overall_complexity']}")
    print(f"• Recommendations: {len(analysis_result['recommendations'])}")

if __name__ == "__main__":
    print("🧪 Running test analysis demonstration...")
    generate_test_outputs()
    print("\n🎉 Test completed! Check the 'test_output' directory for generated files.") 