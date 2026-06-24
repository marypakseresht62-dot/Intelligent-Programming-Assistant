import os
import re
import requests
from langchain_core.tools import tool


def _parse_github_url(url: str) -> tuple[str, str] | None:
    match = re.search(r"github\.com/([^/]+)/([^/]+)", url)
    if match:
        return match.group(1), match.group(2)
    return None


def _fetch_repo_info(owner: str, repo: str) -> dict:
    token = os.getenv("GITHUB_TOKEN")
    headers = {"Authorization": f"token {token}"} if token else {}
    base = f"https://api.github.com/repos/{owner}/{repo}"

    info = requests.get(base, headers=headers, timeout=10).json()

    # Fetch top-level files
    contents = requests.get(f"{base}/contents", headers=headers, timeout=10).json()
    file_names = [f["name"] for f in contents if isinstance(contents, list)]

    # Fetch README if exists
    readme = ""
    readme_resp = requests.get(f"{base}/readme", headers=headers, timeout=10)
    if readme_resp.status_code == 200:
        import base64
        readme_data = readme_resp.json()
        try:
            readme = base64.b64decode(readme_data["content"]).decode("utf-8")[:1500]
        except Exception:
            readme = ""

    return {
        "name": info.get("name"),
        "description": info.get("description"),
        "language": info.get("language"),
        "stars": info.get("stargazers_count"),
        "forks": info.get("forks_count"),
        "open_issues": info.get("open_issues_count"),
        "files": file_names,
        "readme_preview": readme,
    }


@tool
def github_reviewer(repo_url: str, level: str = "beginner") -> str:
    """
    Review a GitHub repository and provide educational feedback.
    Fetches repo metadata, file structure, and README, then asks the LLM
    to give structured feedback tailored to the student's level.
    Use when the user provides a GitHub URL and asks for a review or feedback.
    """
    parsed = _parse_github_url(repo_url)
    if not parsed:
        return "Could not parse GitHub URL. Please provide a valid URL like https://github.com/owner/repo"

    owner, repo = parsed
    try:
        data = _fetch_repo_info(owner, repo)
    except Exception as e:
        return f"Failed to fetch repo info: {e}"

    return (
        f"GITHUB_REVIEW|level={level}\n"
        f"Repository: {data['name']}\n"
        f"Description: {data['description']}\n"
        f"Primary Language: {data['language']}\n"
        f"Stars: {data['stars']} | Forks: {data['forks']} | Open Issues: {data['open_issues']}\n"
        f"Top-level files: {', '.join(data['files'][:20])}\n"
        f"README preview:\n{data['readme_preview']}\n\n"
        "Based on the above, provide structured feedback covering:\n"
        "1. Code structure and organization\n"
        "2. Documentation quality\n"
        "3. Best practices observed or missing\n"
        "4. Specific improvements the student should make\n"
        f"Tailor the feedback depth and language to a {level} student."
    )
