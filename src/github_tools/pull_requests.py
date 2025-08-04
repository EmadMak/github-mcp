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
                        body: Optional[str] = NotSet) -> str:
    """
    This  accesses the specified repository,
    and then creates a new pull request with the provided details.

    Args:
        repo_name (str): The name of the repository.
        base (str): The name of the branch into which the changes will be merged.
        head (str): The name of the branch that contains the changes.
        title (str): An optional title for the pull request.
        body (str): An optional detailed description of the pull request.

    Returns:
        A string indicating the successful creation of the pull request,
        or None if an error occurs.
    """
    try:
        repo = user.get_repo(repo_name)
        repo.create_pull(base=base, head=head, title=title, body=body)
        return "Pull request created successfully"
    except Exception as e:
        return f"Error during pull request creation: {e}"

@pull_requests_mcp.tool
def list_pull_requests(repo_name: str,
                       state: Optional[str] = NotSet,
                       base: Optional[str] = NotSet,
                       head: Optional[str] = NotSet
                       ) -> List[str] | str:
    """Lists pull requests for a given repository with optional filters.

    This tool retrieves pull requests from a specified repository.
    The list can be filtered by the state of the pull request, the base branch,
    and the head branch.

    Args:
        repo_name (str): The name of the repository.
        state (str): The state of the pull requests to list. Can be one of
               'open', 'closed', or 'all'. Defaults to 'open'.
        base (str): The branch to which the pull requests are targeted.
        head (str): The branch from which the pull requests originated.

    Returns:
        A list of pull request titles that match the filters.
        An error message string if an error occurs.
    """
    try:
        repo = user.get_repo(repo_name)
        prs = repo.get_pulls(state=state, base=base, head=head)
        return [pr.title for pr in prs]
    except Exception as e:
        return f"Error during listing PRs: {e}"

@pull_requests_mcp.tool
def summarize_pull_request(repo_name: str, pr_number: int) -> Dict[str, Any] | str:
    """Retrieves key details of a specific pull request for summarization.

    This function fetches a particular pull request from a specified repository
    by its number and extracts its title, body, and state. This information
    is intended to be passed to an LLM for summarization.

    Args:
        repo_name (str): The name of the repository.
        pr_number (int): The number of the pull request to retrieve.

    Returns:
        A dictionary containing the 'title', 'body', and 'state' of the
        pull request if found.
        An error message string if an error occurs.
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
        return f"Error during summarizing PR: {e}"

@pull_requests_mcp.tool
def merge_pull_request(repo_name: str, pr_number: int, commit_message: Optional[str] = NotSet) -> str:
    """Merges a specified pull request into its base branch.

    This function attempts to merge an open pull request in a given repository.
    The user must provide the pull request number. An optional commit message
    can be supplied for the merge commit.

    Args:
        repo_name (str): The name of the repository.
        pr_number (int): The number of the pull request to merge.
        commit_message (str): An optional message to use for the merge commit.
                        If not provided, GitHub will use its default message.

    Returns:
        A string indicating the result of the merge operation, such as
        success, failure, or an error message.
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
    """Closes a pull request in a repository without merging it.

    This function changes the state of a specified pull request to 'closed'.
    It requires the repository name and the pull request number. Optionally,
    the title and body of the pull request can be updated at the same time.

    Args:
        repo_name (str): The name of the repository.
        pr_number (int): The number of the pull request to close.
        title (str): An optional new title for the pull request.
        body (str): An optional new body for the pull request.

    Returns:
        A string confirming the successful closure of the pull request or an
        error message if the operation fails.
    """
    try:
        assert(pr_number, "Must provide pr_number")
        repo = user.get_repo(repo_name)
        pr = repo.get_pull(number=pr_number)
        pr.edit(title=title, body=body, state="closed")
        return "PR closed successfully"
    except Exception as e:
        return f"Error during closing PR: {e}"

