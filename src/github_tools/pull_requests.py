from github import Github
from github.GithubObject import NotSet
from core.github_client import user
from fastmcp import FastMCP
from typing import Optional, List, Dict, Any

pull_requests_mcp = FastMCP("pull_requests_mcp")

@pull_requests_mcp.tool
def create_pull_request(repo_name: str, 
                        base: str, 
                        head: str, 
                        title: Optional[str] = NotSet,
                        body: Optional[str] = NotSet) -> Optional[str]:
    """This tools is used for creating github pull requests. Make sure to always provide a title and body for the PR."""
    try:
        repo = user.get_repo(repo_name)
        repo.create_pull(base=base, head=head, title=title, body=body)
        return "Pull request created successfully"
    except Exception as e:
        print(f"Error during pull request creation: {e}")
        return

@pull_requests_mcp.tool
def list_pull_requests(repo_name: str,
                       state: Optional[str] = NotSet,
                       base: Optional[str] = NotSet,
                       head: Optional[str] = NotSet
                       ) -> Optional[List[str]]:
    """
    This tools is used for listing pull requests in a given repo based on a few optional filters.
    If no details are provided about the state, head, and base then leave these fields empty.
    """
    try:
        repo = user.get_repo(repo_name)
        prs = repo.get_pulls(state=state, base=base, head=head)
        return [pr.title for pr in prs]
    except Exception as e:
        print(f"Error during listing PRs: {e}")
        return

@pull_requests_mcp.tool
def summarize_pull_request(repo_name: str, pr_number: int) -> Optional[Dict[str, Any]]:
    """
    This tool is used for providing pull request details to an LLM to summerize.
    If the user doesn't provide a PR number then prompt then to provide it
    """
    try:
        repo = user.get_repo(repo_name)
        pr = repo.get_pull(number=pr_number)
        return {
                "title": pr.title,
                "body": pr.body,
                "state": pr.state,
                }
    except Exception as e:
        print(f"Error during summarizing PR: {e}")
        return

@pull_requests_mcp.tool
def merge_pull_request(repo_name: str, pr_number: int, commit_message: Optional[str] = NotSet) -> Optional[str]:
    """
    This tool is used for merging pull requests. Make sure the user always provides a PR number. if this fails display the error message to the user
    """
    try:
        repo = user.get_repo(repo_name)
        pr = repo.get_pull(number=pr_number)
        merge_status = pr.merge(commit_message=commit_message)
        if merge_status.merged:
            return "Pull request merged successfully"
        return f"Merge failed: {merge_status.message}"
    except Exception as e:
        return f"Error during Merging PR: {e}"

@pull_requests_mcp.tool
def close_pull_request(repo_name: str, 
                       pr_number: int, 
                       title: Optional[str] = NotSet,
                       body: Optional[str] = NotSet,
                       ) -> str:
    """This tool is used for closed pull requests. Make sure the user always provides a pr number"""
    try:
        assert(pr_number, "Must provide pr_number")
        repo = user.get_repo(repo_name)
        pr = repo.get_pull(number=pr_number)
        pr.edit(title=title, body=body, state="closed")
        return "PR closed successfully"
    except Exception as e:
        return f"Error during closing PR: {e}"

