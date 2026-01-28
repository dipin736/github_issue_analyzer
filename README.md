# GitHub Issue Analyzer with LLM

## Overview

This is a backend service that allows you to:

1. Fetch and locally cache open GitHub issues from a repository.
2. Analyze the cached issues using a natural language prompt with a Large Language Model (LLM).

The project is built using **Python FastAPI** and uses **JSON files for local caching**.


---

## Features

* **POST /scan**: Fetches open issues from a GitHub repo and caches them locally.
* **POST /analyze**: Analyzes cached issues with an LLM and returns a readable summary.
* Local storage is in JSON files for simplicity and easy inspection.
* Mock LLM responses are provided if the API key fails or quota is exceeded.

---



## Installation

1. Clone the repository:

```bash
git clone <YOUR_REPO_URL>
cd github_issue_analyzer
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

```bash
venv\Scripts\activate
```


4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Set your OpenAI API key as an environment variable:

```bash
export OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxxx"
```


## Running the Server

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

* The server will run at: `http://127.0.0.1:8000`
* Swagger docs available at: `http://127.0.0.1:8000/docs`

---

## API Endpoints

### 1. **POST /scan**

Fetch and cache GitHub issues.

**Request Body (JSON):**

```json
{
  "repo": "octocat/Hello-World"
}
```

**Response:**

```json
{
  "repo": "octocat/Hello-World",
  "issues_fetched": 5,
  "cached_successfully": true
}
```
![alt text](<Screenshot 2026-01-27 221434.png>)
---

### 2. **POST /analyze**

Analyze cached issues with an LLM.

**Request Body (JSON):**

```json
{
  "repo": "octocat/Hello-World",
  "prompt": "Summarize key issues and suggest fixes"
}
```
![alt text](<Screenshot 2026-01-27 221344.png>)
**Response:**

```json
{
  "analysis": "<LLM-generated text>"
}
```

> If your OpenAI API key has no quota, the server will return a **mock response**:

```json
{
  "analysis": "Mock response (LLM unavailable): Issues were analyzed successfully."
}
```

---

## Local Storage Choice

* **JSON files** were chosen for simplicity:

  * Easy to inspect manually.
  * Persistent across server restarts.
  * Works well for small to medium repositories.

---

## AI Prompts Used

### 1. Development & Code Assistance

* "Write a FastAPI endpoint to fetch GitHub issues"
* "Write a function to cache data in JSON files"
* "Write a function to call OpenAI GPT and get a summary of issues"

### 2. LLM Request Construction

* "Summarize key issues and suggest fixes"
* "Analyze the following GitHub issues and recommend what maintainers should fix first"

---

