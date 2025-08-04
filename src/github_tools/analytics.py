from core.github_client import user
from fastmcp import FastMCP
from typing import Optional, Dict, Any

analytics_mcp = FastMCP("analytics_mcp")

@analytics_mcp.tool
def get_repo_health_overview(repo_name: str) -> Dict[str, Any] | str:
    """Gets a high-level overview of a repository's key metrics.

    This tool retrieves key health indicators for a specified GitHub repository,
    including star count, fork count, number of open issues, and the last
    pushed date.

    Args:
        repo_name: The name of the repository.

    Returns:
        A dictionary containing the repository's health metrics on success:
            - "star_count" (int): The number of stars the repository has.
            - "forks_count" (int): The number of times the repository has been forked.
            - "open_issues_count" (int): The number of open issues.
            - "last_pushed_date" (datetime): The timestamp of the last push.
        A string containing an error message if fetching the repository data fails.
    """
    try:
        assert(repo_name, "repository name must be specified")
        repo = user.get_repo(repo_name)
        return {
                "star_count": repo.stargazers_count,
                "forks_count": repo.forks_count,
                "open_issues_count": repo.open_issues_count,
                "last_pushed_date": repo.pushed_at
                }
    except Exception as e:
        return f"Error while getting repo analytics: {e}"

