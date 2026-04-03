import requests
from config import GITHUB_TOKEN, GITHUB_API_URL

headers = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}

def get_repos(username):
    url = f"{GITHUB_API_URL}/users/{username}/repos"
    response = requests.get(url, headers=headers)
    return response.json()

def list_issues(owner, repo):
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    response = requests.get(url, headers=headers)
    return response.json()

def create_issue(owner, repo, title, body):
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    payload = {
        "title": title,
        "body": body
    }
    response = requests.post(url, json=payload, headers=headers)
    return response.json()
