from github import Github
from github.GithubObject import NotSet
from core.github_client import user
from fastmcp import FastMCP, Context
from typing import List

repo_management_mcp = FastMCP("repo_management_mcp")

@repo_management_mcp.tool
def create_repo(name: str, private: bool = NotSet) -> str:
    """This tool is used to create a new github repository"""
    try:
       repo = user.create_repo(name=name, private=private)
       return repo.full_name
    except Exception as e:
       print(f"Error creating repo: {e}")
       return

@repo_management_mcp.tool
def delete_repo(name: str):
    """
    This tool is used to delete a github repo.
    This action is destructive so make sure to only delete the repository provided in the prompt
    """
    try:
        repo = user.get_repo(name)
        repo.delete()
        print("Repo deleted successfully")
    except Exception as e:
        print(f"Error deleting repo: {e}")

@repo_management_mcp.tool
def list_repos() -> List[str]:
    """This tool is used to list all the available repos for the user"""
    try:
        repos = user.get_repos()
        repos_names = [repo.name for repo in repos]
        return repos_names
    except Exception as e:
        print(f"Error listing repos: {e}")
        return

