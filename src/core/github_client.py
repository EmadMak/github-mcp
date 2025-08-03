import os
from github import Github
from dotenv import load_dotenv

load_dotenv()

PAT = os.getenv("GITHUB_PAT")
USERNAME = os.getenv("GITHUB_USERNAME")

if not PAT or not USERNAME:
    raise ValueError("GITHUB_PAT and GITHUB_USERNAME must be set in .env file")

try:
    g = Github(PAT)
    user = g.get_user(USERNAME)
except Exception as e:
    raise RuntimeError(f"Failed to authenticate with github: {e}")
