import os
from github import Github

PAT = os.getenv("GITHUB_PAT")
USERNAME = os.getenv("GITHUB_USERNAME")

if not PAT or not USERNAME:
    raise ValueError("GITHUB_PAT and GITHUB_USERNAME must be set in .env file")

try:
    g = Github(PAT)
    user = g.get_user()
except Exception as e:
    raise RuntimeError(f"Failed to authenticate with github: {e}")
