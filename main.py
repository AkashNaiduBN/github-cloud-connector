from fastapi import FastAPI, HTTPException
from github_service import get_repos, list_issues, create_issue

app = FastAPI()

@app.get("/")
def home():
    return {"message": "GitHub Connector Running"}

@app.get("/repos/{username}")
def fetch_repos(username: str):
    data = get_repos(username)
    if isinstance(data, dict) and data.get("message"):
        raise HTTPException(status_code=400, detail=data["message"])
    return data

@app.get("/issues/{owner}/{repo}")
def fetch_issues(owner: str, repo: str):
    data = list_issues(owner, repo)
    return data

@app.post("/create-issue")
def add_issue(owner: str, repo: str, title: str, body: str):
    data = create_issue(owner, repo, title, body)
    if data.get("message"):
        raise HTTPException(status_code=400, detail=data["message"])
    return data
