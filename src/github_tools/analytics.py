from core.github_client import user
from fastmcp import FastMCP
from typing import Optional, Dict, Any

analytics_mcp = FastMCP("analytics_mcp")

@analytics_mcp.tool
def get_repo_health_overview(repo_name: str) -> Optional[Dict[str, Any]]:
    """This tool is used for getting a high-level overview of a repositories key metrics"""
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
        print(f"Error while getting repo analytics: {e}")

