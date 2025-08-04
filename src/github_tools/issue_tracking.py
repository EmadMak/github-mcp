from github.Repository import Repository
from github.GithubObject import NotSet
from core.github_client import user
from fastmcp import FastMCP
from typing import Optional, List, Any, Dict

issue_tracking_mcp = FastMCP("issue_tracking_mcp")

@issue_tracking_mcp.tool
def create_issue(repo_name: str,
                 title: str,
                 body: str,
                 assignees: Optional[List[str]] = NotSet,
                 labels: Optional[List[str]] = NotSet
                 ) -> str:
    """Creates a new issue in a specified GitHub repository.

    This tool creates a new issue with a title and body.
    Optionally, it can assign the issue to one or more users and apply labels.

    Args:
        repo_name (str): The name of the repository.
        title (str): The title of the new issue.
        body (str): The main content/description of the issue. Supports Markdown.
        assignees (List[str]): An optional list of GitHub usernames to assign to the issue.
        labels (List[str]): An optional list of label names to apply to the issue.

    Returns:
        A success message string if the issue is created successfully.
        An error message string if the issue creation fails.
    """
    try:
        repo = user.get_repo(repo_name)
        repo.create_issue(title=title, body=body, assignees=assignees, labels=labels)
        return "Issue created successfully"
    except Exception as e:
        return  f"Error creating issue: {e}"

@issue_tracking_mcp.tool
def summarize_issue(repo_name: str, issue_number: int) -> Dict[str, Any] | str:
    """Retrieves detailed information about a specific issue.

    This tool fetches the key details of a single repository issue by its
    number. The returned data can be used by an LLM to provide a summary
    or answer questions about the issue.

    Args:
        repo_name (str): The name of the repository.
        issue_number (int): The number of the issue to retrieve.

    Returns:
        A dictionary containing the issue's details on success:
            - "title" (str): The title of the issue.
            - "state" (str): The current state (e.g., "open", "closed").
            - "labels" (list): A list of labels applied to the issue.
            - "assignees" (list): A list of users assigned to the issue.
            - "body" (str): The main content/description of the issue.
        An error message string if the issue cannot be found or another error occurs.
    """
    try:
        repo = user.get_repo(repo_name)

        assert issue_number in [issue.number for issue in repo.get_issues()], "Specified issue number doesn't exist"

        issue = repo.get_issue(issue_number)
        labels = [label.name for label in issue.labels]
        assignees = [assignee.login for assignee in issue.assignees]
        return {
                "title": issue.title,
                "state": issue.state,
                "labels": labels,
                "assignees": assignees,
                "body": issue.body
                }
    except Exception as e:
        return f"Error summarizing issue: {e}"

@issue_tracking_mcp.tool
def list_issues(repo_name: str,
                filter_by_state: Optional[str] = "open",
                filter_by_assignee: Optional[str] = NotSet,
                filter_by_labels: Optional[List[str]] = NotSet) -> List[str] | str:
    """Retrieves issue titles from a repository, with optional filtering.

    This tool fetches a list of issue titles based on specified criteria.
    You can filter by state, assignee, and labels. If no filters
    are provided, it defaults to returning all open issues.

    Args:
        repo_name (str): The name of the repository.
        filter_by_state (str): Optional. The state to filter by (e.g., "open", "closed").
            Defaults to "open".
        filter_by_assignee (str): Optional. A GitHub username to filter issues by.
        filter_by_labels (List[str]): Optional. A list of label names. Issues must have all
            specified labels to be included.

    Returns:
        A list of strings, where each string is an issue title, on success.
        An error message string if the issues cannot be retrieved.
    """
    try:
        repo = user.get_repo(repo_name)
        issues = repo.get_issues(state=filter_by_state,
                                 assignee=filter_by_assignee,
                                 labels=filter_by_labels)
        return [issue.title for issue in issues]
    except Exception as e:
        return f"Error retrieving issues: {e}"

@issue_tracking_mcp.tool
def close_issues(repo_name: str,
                 issue_numbers: Optional[List[int]] = NotSet,
                 close_all_open: bool = False) -> str:
    """Closes either the specified issues or all open issues in a specified repository.

    This tool operates in one of two modes:
    1.  Close specific issues by providing their numbers in `issue_numbers`.
    2.  Close all issues by setting `close_all_open` to True.

    `close_all_open` will always override `issue_number`. So providing `issue_number`
    when `close_all_open` is entirely optional.

    Args:
        repo_name (str): The name of the repository.
        issue_numbers (int): An optional list of issue numbers to close.
        close_all_open (bool): If True, all open issues in the repository will be
            closed. Defaults to False.

    Returns:
        A string confirming the successful closing of issues.
        An error message string if the operation fails.
    """
    try:
        if not issue_numbers and not close_all_open:
            return "Error: You must specify issue numbers or set close_all_open to True."

        repo = user.get_repo(repo_name)
        if close_all_open:
            issues = repo.get_issues(state="open")
        else:
            issues = [repo.get_issue(number=issue_number) for issue_number in issue_numbers]

        count = 0
        for issue in issues:
            issue.edit(state="closed")
            count += 1
        return f"Successfully closed {count} issue(s)."
    except Exception as e:
        return f"Error closing issues: {e}"










