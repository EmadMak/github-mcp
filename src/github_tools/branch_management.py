from github.GithubObject import NotSet
from core.github_client import user
from fastmcp import FastMCP
from typing import List, Optional

branch_management_mcp = FastMCP("branch_management_mcp")

@branch_management_mcp.tool
def get_branches_list(repo_name: str) -> List[str] | str:
    """Lists all branch names for a specified repository.

    This tool connects to the repository and retrieves a complete list of all
    its branch names.

    Args:
        repo_name: The name of the repository.

    Returns:
        A list of strings, where each string is a branch name, on success.
        An error message string if the branches cannot be listed.
    """
    try:
        assert(repo_name, "repository name must be specified")
        repo = user.get_repo(repo_name)
        branches = repo.get_branches()
        return [branch.name for branch in branches]
    except Exception as e:
        return f"Error listing branches: {e}"

@branch_management_mcp.tool
def get_default_branch(repo_name: str) -> str:
    """Gets the name of the default branch for a specified repository.

    This tool retrieves the repository's configured default branch, which is
    typically "main" or "master".

    Args:
        repo_name: The name of the repository.

    Returns:
        The name of the default branch as a string on success.
        An error message string if the default branch cannot be retrieved.
    """
    try:
        assert(repo_name, "repository name must be specified")
        repo = user.get_repo(repo_name)
        default_branch = repo.default_branch
        return default_branch
    except Exception as e:
        return f"Error retrieving default branch: {e}"
