from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from enum import Enum

class ComplexityLevel(str, Enum):
    """Enumeration for complexity levels"""
    SIMPLE = "Simple"
    MEDIUM = "Medium"
    COMPLEX = "Complex"

class MaintainabilityLevel(str, Enum):
    """Enumeration for maintainability levels"""
    GOOD = "Good"
    FAIR = "Fair"
    POOR = "Poor"

class TechnicalDebtLevel(str, Enum):
    """Enumeration for technical debt levels"""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class PriorityLevel(str, Enum):
    """Enumeration for priority levels"""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class ImpactType(str, Enum):
    """Enumeration for impact types"""
    POSITIVE = "Positive"
    NEGATIVE = "Negative"
    NEUTRAL = "Neutral"

class ProjectOverview(BaseModel):
    """Model for project overview information"""
    name: str = Field(description="Project name")
    description: str = Field(description="High-level description of what the project does")
    main_technologies: List[str] = Field(description="List of main technologies used")
    architecture: str = Field(description="Brief description of the architecture")
    purpose: str = Field(description="What problem does this project solve?")

class KeyComponent(BaseModel):
    """Model for key component information"""
    name: str = Field(description="Component name")
    type: str = Field(description="Component type (Controller/Service/Model/etc)")
    description: str = Field(description="What this component does")
    responsibilities: List[str] = Field(description="List of component responsibilities")

class MethodFunction(BaseModel):
    """Model for method/function information"""
    name: str = Field(description="Method/function name")
    signature: str = Field(description="Method signature")
    description: str = Field(description="What this method does")
    parameters: List[str] = Field(description="List of parameters")
    return_type: str = Field(description="Return type")
    complexity: ComplexityLevel = Field(description="Method complexity level")
    file_path: Optional[str] = Field(default=None, description="File where method is defined")

class CodeComplexity(BaseModel):
    """Model for code complexity analysis"""
    overall_complexity: ComplexityLevel = Field(description="Overall complexity level")
    complexity_factors: List[str] = Field(description="List of complexity factors")
    maintainability: MaintainabilityLevel = Field(description="Code maintainability level")
    technical_debt: TechnicalDebtLevel = Field(description="Technical debt level")

class NotableAspect(BaseModel):
    """Model for notable aspects"""
    aspect: str = Field(description="Description of notable aspect")
    impact: ImpactType = Field(description="Impact type")
    details: str = Field(description="Additional details")

class Recommendation(BaseModel):
    """Model for recommendations"""
    category: str = Field(description="Category (Performance/Security/Code Quality/etc)")
    recommendation: str = Field(description="Specific recommendation")
    priority: PriorityLevel = Field(description="Priority level")

class MethodStatistics(BaseModel):
    """Model for method statistics"""
    total_methods: int = Field(description="Number of methods found")
    average_complexity: str = Field(description="Average complexity level")
    most_complex_methods: List[str] = Field(description="List of complex methods")

class ComprehensiveAnalysis(BaseModel):
    """Model for comprehensive analysis response"""
    project_overview: ProjectOverview = Field(description="Project overview information")
    key_components: List[KeyComponent] = Field(description="List of key components")
    methods_and_functions: List[MethodFunction] = Field(description="List of methods and functions")
    code_complexity: CodeComplexity = Field(description="Code complexity analysis")
    notable_aspects: List[NotableAspect] = Field(description="List of notable aspects")
    recommendations: List[Recommendation] = Field(description="List of recommendations")

class MethodsAnalysis(BaseModel):
    """Model for methods-focused analysis response"""
    methods_and_functions: List[MethodFunction] = Field(description="List of methods and functions")
    method_statistics: MethodStatistics = Field(description="Method statistics")

class OverviewAnalysis(BaseModel):
    """Model for overview analysis response"""
    project_overview: ProjectOverview = Field(description="Project overview information")
    key_features: List[str] = Field(description="List of key features")
    project_structure: str = Field(description="Description of how the project is organized")
    deployment: str = Field(description="How the project is deployed/run")

class AnalysisResponse(BaseModel):
    """Base model for analysis responses"""
    success: bool = Field(description="Whether the analysis was successful")
    data: Optional[ComprehensiveAnalysis | MethodsAnalysis | OverviewAnalysis] = Field(
        default=None, 
        description="Analysis data"
    )
    error: Optional[str] = Field(default=None, description="Error message if analysis failed")
    analysis_type: str = Field(description="Type of analysis performed")

class LLMResponse(BaseModel):
    """Model for raw LLM response with validation"""
    content: str = Field(description="Raw LLM response content")
    model: str = Field(description="Model used for analysis")
    tokens_used: Optional[int] = Field(default=None, description="Number of tokens used")
    analysis_type: str = Field(description="Type of analysis performed") 