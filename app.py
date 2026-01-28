from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from utils import fetch_github_issues, load_cached_issues, save_cached_issues, analyze_with_llm

app = FastAPI(title="GitHub Issue Analyzer")

class ScanRequest(BaseModel):
    repo: str

class AnalyzeRequest(BaseModel):
    repo: str
    prompt: str

@app.post("/scan")
def scan(request: ScanRequest):
    repo = request.repo

    try:
        issues = fetch_github_issues(repo)
        save_cached_issues(repo, issues)
        return {
            "repo": repo,
            "issues_fetched": len(issues),
            "cached_successfully": True
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze")
def analyze(request: AnalyzeRequest):
    repo = request.repo
    prompt = request.prompt

    issues = load_cached_issues(repo)
    if not issues:
        raise HTTPException(status_code=404, detail="No cached issues found for this repo")

    try:
        analysis = analyze_with_llm(issues, prompt)
        return {"analysis": analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
