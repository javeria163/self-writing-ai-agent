import os
import requests
import base64
from datetime import datetime

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
GITHUB_REPO = os.environ.get("GITHUB_REPO")

headers = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

def create_pr(task: str, code: str, tests: str):
    branch_name = f"agent/task-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    
    # Get main branch SHA
    ref_url = f"https://api.github.com/repos/{GITHUB_REPO}/git/ref/heads/main"
    ref = requests.get(ref_url, headers=headers).json()
    sha = ref["object"]["sha"]
    
    # Create new branch
    requests.post(
        f"https://api.github.com/repos/{GITHUB_REPO}/git/refs",
        headers=headers,
        json={"ref": f"refs/heads/{branch_name}", "sha": sha}
    )
    
    # Create solution file
    content = f"# Solution\n\n{code}\n\n# Tests\n\n{tests}"
    encoded = base64.b64encode(content.encode()).decode()
    
    requests.put(
        f"https://api.github.com/repos/{GITHUB_REPO}/contents/solution.py",
        headers=headers,
        json={
            "message": f"Add solution for: {task[:50]}",
            "content": encoded,
            "branch": branch_name
        }
    )
    
    # Open PR
    pr = requests.post(
        f"https://api.github.com/repos/{GITHUB_REPO}/pulls",
        headers=headers,
        json={
            "title": f"🤖 Agent Solution: {task[:60]}",
            "body": f"## Task\n{task}\n\n## Code\n```python\n{code}\n```\n\n## Tests\n```python\n{tests}\n```",
            "head": branch_name,
            "base": "main"
        }
    ).json()
    
    print(f"🚀 PR opened: {pr.get('html_url', 'Check GitHub!')}")
    return pr.get("html_url")