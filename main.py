from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from codebase_analyzer import CodebaseAnalyzer
from github_fetcher import GitHubFetcher

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Codebase Analysis using LLM",
    description="A tool to analyze codebases and extract structured knowledge using LLM",
    version="1.0.0"
)

class AnalysisRequest(BaseModel):
    repository_url: str = "https://github.com/janjakovacevic/SakilaProject"
    analysis_type: str = "comprehensive"  # comprehensive, methods, overview

class AnalysisResponse(BaseModel):
    success: bool
    data: dict
    message: str

@app.get("/")
async def root():
    return {"message": "Codebase Analysis using LLM API"}

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_codebase(request: AnalysisRequest):
    """
    Analyze a GitHub repository and extract structured knowledge using LLM
    """
    try:
        # Initialize components
        github_fetcher = GitHubFetcher()
        analyzer = CodebaseAnalyzer()
        
        # Fetch repository content
        print(f"Fetching repository: {request.repository_url}")
        repo_content = await github_fetcher.fetch_repository(request.repository_url)
        
        if not repo_content:
            raise HTTPException(status_code=404, detail="Repository not found or empty")
        
        # Analyze the codebase
        print("Analyzing codebase with LLM...")
        analysis_result = await analyzer.analyze_codebase(
            repo_content, 
            analysis_type=request.analysis_type
        )
        
        return AnalysisResponse(
            success=True,
            data=analysis_result,
            message="Analysis completed successfully"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Codebase Analysis API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 