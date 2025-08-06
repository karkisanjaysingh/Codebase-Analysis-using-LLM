# Codebase Analysis using LLM

A powerful tool for analyzing GitHub repositories and extracting structured knowledge using Large Language Models (LLM). This project demonstrates effective methodologies for code analysis and LLM integration while adhering to best practices.

## 🎯 Project Overview

This tool analyzes the [SakilaProject](https://github.com/janjakovacevic/SakilaProject) GitHub repository and extracts structured insights including:

- **High-level project overview** and purpose
- **Key methods and function signatures** with descriptions
- **Code complexity analysis** and maintainability assessment
- **Notable aspects** and patterns in the codebase
- **Actionable recommendations** for improvement

## 🚀 Features

- **FastAPI Web API**: RESTful endpoints for codebase analysis
- **Langchain Integration**: Seamless LLM interaction using OpenAI
- **GitHub API Integration**: Automatic repository content fetching
- **Token Management**: Efficient handling of large codebases within token limits
- **Structured Output**: JSON and human-readable report generation
- **Multiple Analysis Types**: Comprehensive, methods-focused, and overview analysis
- **Command Line Interface**: Easy-to-use CLI for batch processing

## 🛠️ Technology Stack

- **FastAPI**: Modern web framework for building APIs
- **Langchain**: Framework for LLM application development
- **OpenAI GPT-3.5-turbo**: Advanced language model for code analysis
- **PyGithub**: Python library for GitHub API integration
- **Pydantic**: Data validation and settings management
- **Tiktoken**: Token counting for efficient LLM usage

## 📋 Requirements

- Python 3.8+
- OpenAI API key
- GitHub access (optional, for private repositories)

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Codebase-Analysis-using-LLM
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   # Create .env file
   echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
   
   # Optional: GitHub token for private repositories
   echo "GITHUB_TOKEN=your_github_token_here" >> .env
   ```

## 📖 Usage

### Command Line Interface

**Basic analysis of SakilaProject**:
```bash
python cli.py
```

**Analyze a specific repository**:
```bash
python cli.py --repo https://github.com/user/repo
```

**Methods-focused analysis**:
```bash
python cli.py --type methods
```

**Generate all output formats**:
```bash
python cli.py --save-json --save-summary
```

**Custom output directory**:
```bash
python cli.py --output-dir ./results
```

### FastAPI Web Server

**Start the server**:
```bash
python main.py
```

**API Endpoints**:
- `GET /`: Health check
- `GET /health`: Service status
- `POST /analyze`: Analyze a repository

**Example API request**:
```bash
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{
       "repository_url": "https://github.com/janjakovacevic/SakilaProject",
       "analysis_type": "comprehensive"
     }'
```

## 📊 Output Formats

### 1. Structured JSON Output
```json
{
  "metadata": {
    "generated_at": "2024-01-15T10:30:00",
    "repository": "SakilaProject",
    "analysis_type": "comprehensive",
    "version": "1.0.0"
  },
  "analysis_results": {
    "project_overview": {
      "name": "SakilaProject",
      "description": "Web app front end for Sakila film database",
      "main_technologies": ["Spring Boot", "Thymeleaf", "MySQL"],
      "architecture": "MVC pattern with Spring Boot",
      "purpose": "Film rental business management system"
    },
    "key_components": [...],
    "methods_and_functions": [...],
    "code_complexity": {...},
    "notable_aspects": [...],
    "recommendations": [...]
  }
}
```

### 2. Human-Readable Summary
```
================================================================================
CODEBASE ANALYSIS SUMMARY
Repository: SakilaProject
Generated: 2024-01-15 10:30:00
================================================================================

PROJECT OVERVIEW
----------------------------------------
Name: SakilaProject
Description: Web app front end for Sakila film database
Purpose: Film rental business management system
Technologies: Spring Boot, Thymeleaf, MySQL
Architecture: MVC pattern with Spring Boot

KEY COMPONENTS
----------------------------------------
• FilmController (Controller)
  Description: Handles film-related HTTP requests
  Responsibilities: Browse films, film details, search functionality

...
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes |
| `GITHUB_TOKEN` | GitHub personal access token | No (for public repos) |

### Analysis Types

1. **Comprehensive** (default): Full analysis including overview, methods, complexity, and recommendations
2. **Methods**: Focus on method signatures and function analysis
3. **Overview**: High-level project overview and architecture

## 📁 Project Structure

```
Codebase-Analysis-using-LLM/
├── main.py                 # FastAPI application
├── cli.py                  # Command line interface
├── github_fetcher.py       # GitHub repository fetching
├── codebase_analyzer.py    # Core LLM analysis logic
├── output_generator.py     # Output file generation
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── output/                # Generated output files
    ├── SakilaProject_analysis_20240115_103000.json
    ├── SakilaProject_summary_20240115_103000.txt
    └── SakilaProject_methods_20240115_103000.json
```

## 🔍 Analysis Capabilities

### Code Understanding
- **Project Purpose**: Identifies what the project does and solves
- **Architecture**: Understands the overall system design
- **Technology Stack**: Recognizes frameworks, libraries, and tools used

### Method Analysis
- **Function Signatures**: Extracts method names, parameters, and return types
- **Complexity Assessment**: Evaluates method complexity (Simple/Medium/Complex)
- **Purpose Description**: Understands what each method does

### Quality Assessment
- **Code Complexity**: Overall complexity evaluation
- **Maintainability**: Code maintainability assessment
- **Technical Debt**: Identifies potential technical debt areas
- **Recommendations**: Actionable improvement suggestions

## 🎯 Best Practices Implemented

1. **Token Management**: Efficient chunking to stay within LLM token limits
2. **Error Handling**: Robust error handling and graceful degradation
3. **Modular Design**: Clean separation of concerns across modules
4. **Structured Output**: Consistent, machine-readable JSON format
5. **Documentation**: Comprehensive documentation and usage examples
6. **Type Safety**: Pydantic models for data validation
7. **Async Support**: Non-blocking operations for better performance

## 🔄 API Response Format

```json
{
  "success": true,
  "data": {
    "project_overview": {...},
    "key_components": [...],
    "methods_and_functions": [...],
    "code_complexity": {...},
    "notable_aspects": [...],
    "recommendations": [...]
  },
  "message": "Analysis completed successfully"
}
```

## 🚀 Running the Application

### Development Mode
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export OPENAI_API_KEY=your_key_here

# Run CLI
python cli.py

# Or run FastAPI server
python main.py
```

### Production Mode
```bash
# Using uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000

# Using gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## 📈 Performance Considerations

- **Token Limits**: Automatically chunks large codebases to stay within limits
- **Caching**: Consider implementing caching for repeated analyses
- **Rate Limiting**: Respects API rate limits for both GitHub and OpenAI
- **Memory Management**: Efficient handling of large repository data

## 🔧 Troubleshooting

### Common Issues

1. **OpenAI API Key Missing**:
   ```
   ❌ Error: OPENAI_API_KEY environment variable is required
   ```
   Solution: Set your OpenAI API key in the `.env` file

2. **GitHub Rate Limiting**:
   ```
   Error: API rate limit exceeded
   ```
   Solution: Add GitHub token to `.env` file

3. **Large Repository**:
   ```
   Error: Content too large for analysis
   ```
   Solution: The tool automatically handles large repositories by chunking

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [SakilaProject](https://github.com/janjakovacevic/SakilaProject) - The target repository for analysis
- [Langchain](https://langchain.com/) - LLM application framework
- [FastAPI](https://fastapi.tiangolo.com/) - Modern web framework
- [OpenAI](https://openai.com/) - Advanced language models 