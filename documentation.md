# API Documentation - GitHub Issue Analyzer

This document provides details about the API endpoints, request/response examples, and sample results.

---

## Base URL

```
http://127.0.0.1:8000
```

All endpoints are relative to this base URL.

---

## 1. POST /scan

Fetches open issues from a GitHub repository and caches them locally.

### Request

**Endpoint:**

```
POST /scan
```

**Headers:**

```
Content-Type: application/json
Accept: application/json
```

**Body (JSON):**

```json
{
  "repo": "octocat/Hello-World"
}
```

### Response

**Status Code:** `200 OK`

**Body (JSON):**

```json
{
  "repo": "octocat/Hello-World",
  "issues_fetched": 5,
  "cached_successfully": true
}
```

**Errors:**

* `500 Internal Server Error` → GitHub API failure, invalid repo, or network error.

---

## 2. POST /analyze

Analyzes cached issues using a natural-language prompt and an LLM.

### Request

**Endpoint:**

```
POST /analyze
```

**Headers:**

```
Content-Type: application/json
Accept: application/json
```

**Body (JSON):**

```json
{
  "repo": "octocat/Hello-World",
  "prompt": "Summarize key issues and suggest fixes"
}
```

### Response

**Status Code:** `200 OK`

**Body (JSON):**

```json
{
  "analysis": "The most common issues are related to outdated dependencies, broken links, and missing documentation. It is recommended that the maintainers first update dependencies, fix broken links, and add detailed instructions to the README."
}
```

**Mock Response (if LLM fails or quota exceeded):**

```json
{
  "analysis": "Mock response (LLM unavailable): Issues were analyzed successfully."
}
```

**Errors:**

* `404 Not Found` → No cached issues found for the repo.
* `500 Internal Server Error` → LLM API error or other server-side issue.

---

## Sample Workflow

1. **Scan a repo:**

```bash
curl -X POST http://127.0.0.1:8000/scan \
-H "Content-Type: application/json" \
-d '{"repo": "octocat/Hello-World"}'
```

2. **Analyze cached issues:**

```bash
curl -X POST http://127.0.0.1:8000/analyze \
-H "Content-Type: application/json" \
-d '{"repo": "octocat/Hello-World", "prompt": "Summarize key issues and suggest fixes"}'
```

3. **Inspect cache:**

* JSON files stored in `cache/` directory, e.g., `cache/octocat_Hello-World.json`

---

## Notes

* Always run `/scan` before `/analyze` to ensure issues are cached.
* Mock responses are provided to prevent blocking if OpenAI API key fails or quota is exceeded.
* This documentation can be used as reference for testing with Postman, curl, or any HTTP client.
