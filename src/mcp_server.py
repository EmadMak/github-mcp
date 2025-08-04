from fastmcp import FastMCP
from github import Github
from typing import List
from github_tools.repo_management import repo_management_mcp
from github_tools.issue_tracking import issue_tracking_mcp
from github_tools.pull_requests import pull_requests_mcp
from github_tools.branch_management import branch_management_mcp
from github_tools.analytics import analytics_mcp

mcp = FastMCP("github-mcp-server",
              instructions="""This mcp server provides the tools needed to perform github commands like: 
              1- managing repositories
              2- tracking issues
              3- managing branches
              4- performing analytics
              """)

mcp.mount(repo_management_mcp)
mcp.mount(issue_tracking_mcp)
mcp.mount(pull_requests_mcp)
mcp.mount(branch_management_mcp)
mcp.mount(analytics_mcp)

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=9000
    )
