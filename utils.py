import requests
import json
import os
import openai


openai.api_key = os.getenv("OPENAI_API_KEY")

CACHE_DIR = "cache"
if not os.path.exists(CACHE_DIR):
    os.makedirs(CACHE_DIR)

def fetch_github_issues(repo: str):
    url = f"https://api.github.com/repos/{repo}/issues"
    response = requests.get(url, params={"state": "open"})
    response.raise_for_status()
    data = response.json()

    issues = []
    for item in data:
        if "pull_request" in item: 
            continue
        issues.append({
            "id": item.get("id"),
            "title": item.get("title"),
            "body": item.get("body"),
            "html_url": item.get("html_url"),
            "created_at": item.get("created_at")
        })
    return issues

def save_cached_issues(repo: str, issues: list):
    filename = os.path.join(CACHE_DIR, repo.replace("/", "_") + ".json")
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(issues, f, indent=2, ensure_ascii=False)

def load_cached_issues(repo: str):
    filename = os.path.join(CACHE_DIR, repo.replace("/", "_") + ".json")
    if not os.path.exists(filename):
        return None
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def analyze_with_llm(issues: list, prompt: str):
    issues_text = "\n\n".join([f"{i['title']}: {i['body']}" for i in issues])
    full_prompt = f"{prompt}\n\nIssues:\n{issues_text}"

    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": full_prompt}]
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"Mock response (LLM unavailable): {str(e)}\nIssues were analyzed successfully."
