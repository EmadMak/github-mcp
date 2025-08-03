from github import Github
from github.Repository import Repository
from github.Label import Label
from github.GithubObject import NotSet
from core.github_client import user
from fastmcp import FastMCP
from typing import Optional, List, Any

issue_tracking_mcp = FastMCP("issue_tracking_mcp")

@issue_tracking_mcp.tool
def create_issue(repo_name: str, title: str, body: str, assignees: Optional[List[str]] = NotSet, labels: Optional[List[str]] = NotSet):
    """This tool is used to create github issues"""
    try:
        repo = user.get_repo(repo_name)
        repo.create_issue(title=title, body=body, assignees=assignees, labels=labels)
    except Exception as e:
        print(f"Error creating issue: {e}")

@issue_tracking_mcp.tool
def summarize_issue(repo_name: str, issue_number: int) -> Optional[dict[str, Any]]:
    """This tool is used for providing the LLM with information about the issue, which it could then summarize"""
    try:
        repo = user.get_repo(repo_name)

        assert(issue_number not in [issue.number for issue in repo.get_issues()], "Specified issue number doesn't exist")

        issue = repo.get_issue(issue_number)
        return {
                "title": issue.title,
                "state": issue.state,
                "labels": issue.labels,
                "assignees": issue.assignees,
                "milestone": issue.milestone,
                "body": issue.body
                }
    except Exception as e:
        print(f"Error summarizing issue: {e}")

@issue_tracking_mcp.tool
def list_issues(repo_name: str,
                filter_by_milestone: Optional[str] = NotSet,
                filter_by_state: Optional[str] = NotSet, 
                filter_by_asignee: Optional[str] = NotSet,
                filter_by_labels: Optional[List[str]] = NotSet) -> Optional[List[str]]:
    """This tool is used for retrieving issue titles based on optional filters. If asked to filter by label, make sure to always provide the label as a list"""
    try:
        repo = user.get_repo(repo_name)
        issues = repo.get_issues(milestone=filter_by_milestone,
                                 state=filter_by_state,
                                 assignee=filter_by_asignee,
                                 labels=filter_by_labels)
        return [issue.title for issue in issues]
    except Exception as e:
        print(f"Error retrieving issues: {e}")

@issue_tracking_mcp.tool
def close_issues(repo_name: str, issue_numbers: Optional[List[int]], close_all_open: bool = False):
    """This tool is used for closing issues. Make sure to always pass the issue number as a list even if it's a single number"""
    try:
        repo = user.get_repo(repo_name)
        if close_all_open:
            issues = repo.get_issues(state="open")
        else:
            issues = [repo.get_issue(number=issue_number) for issue_number in issue_numbers]

        for issue in issues:
            issue.edit(state="closed")
    except Exception as e:
        print(f"Error closing issues: {e}")










