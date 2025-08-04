from github.GithubObject import NotSet
from core.github_client import user
from fastmcp import FastMCP
from typing import List

repo_management_mcp = FastMCP("repo_management_mcp")

@repo_management_mcp.tool
def create_repo(name: str, private: bool = NotSet) -> str:
    """Creates a new GitHub repository.

    This tool creates a new repository on GitHub for the authenticated user.

    Args:
        name (str): The name of the repository. This is a required field.
        private (bool): A boolean value to determine if the repository should be private.
                 If not set, it will default to the user's account settings.

    Returns:
        The full name of the newly created repository, in the format 'owner/repo_name'.
        An error message string if the repository creation fails.
    """
    try:
       repo = user.create_repo(name=name, private=private)
       return repo.url
    except Exception as e:
       return f"Error creating repo: {e}"

@repo_management_mcp.tool
def delete_repo(name: str) -> str:
    """Deletes a GitHub repository.

    This is a destructive action and cannot be undone. This tool will permanently
    delete the specified repository, including all of its code, issues, pull requests,
    and other associated data.

    Args:
        name (str): The name of the repository to be deleted.

    Returns:
        A success message if the deletion succeeds.
        An error message string if the repository deletion fails.
    """
    try:
        repo = user.get_repo(name)
        repo.delete()
        return "Repo deleted successfully"
    except Exception as e:
        return f"Error deleting repo: {e}"

@repo_management_mcp.tool
def list_repos() -> List[str] | str:
    """Lists all repositories for the authenticated user.

    This tool retrieves a list of all repositories that the authenticated
    user has access to, including their own repositories and repositories
    they are a collaborator on.

    Returns:
        A list of repository names.
        An error message if an error occurs.
    """
    try:
        repos = user.get_repos()
        repos_names = [repo.name for repo in repos]
        return repos_names
    except Exception as e:
        return f"Error listing repos: {e}"

