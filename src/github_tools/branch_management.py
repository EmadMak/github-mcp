from github.GithubObject import NotSet
from core.github_client import user
from fastmcp import FastMCP
from typing import List, Optional

branch_management_mcp = FastMCP("branch_management_mcp")

@branch_management_mcp.tool
def get_branches_list(repo_name: str) -> Optional[List[str]]:
    """This tool is used for listing the branches of a specified repo"""
    try:
        assert(repo_name, "repository name must be specified")
        repo = user.get_repo(repo_name)
        branches = repo.get_branches()
        return [branch.name for branch in branches]
    except Exception as e:
        print(f"Error listing branches: {e}")

@branch_management_mcp.tool
def get_default_branch(repo_name: str) -> str:
    """This tool is used for returning the default branch of a specified repo"""
    try:
        assert(repo_name, "repository name must be specified")
        repo = user.get_repo(repo_name)
        default_branch = repo.default_branch
        return default_branch
    except Exception as e:
        return f"Error retrieving default branch: {e}"
