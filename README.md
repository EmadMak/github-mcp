# GitHub Actions MCP Server

This project provides a set of tools that allow a Large Language Model (LLM) to execute GitHub commands through a Model Context Protocol (MCP) server built with `fastmcp`.

## Overview

The project consists of three main components:

*   **MCP Server**: A server built with `fastmcp` that exposes tools for interacting with the GitHub API. These tools enable an LLM to perform actions such as managing repositories, branches, issues, and pull requests.
*   **MCP Client**: A FastAPI server that receives prompts as a payload and passes them to the MCP server for execution by the LLM.
*   **Streamlit UI**: A web-based user interface running on port 8501 that provides a convenient way to interact with the system.

The Model Context Protocol (MCP) is a standard that enables secure and standardized communication between LLMs and external tools and data sources. `fastmcp` is a Python framework that simplifies the process of building these MCP servers and clients.

## Getting Started

To get the project up and running, follow these steps:

### 1. Create a `.env` file

Create a file named `.env` in the root of the project and add the following environment variables:

```
GITHUB_PAT=<your_github_personal_access_token>
GITHUB_USERNAME=<your_github_username>
GOOGLE_API_KEY=<your_gemini_api_key>
```

Replace the placeholders with your actual GitHub personal access token, GitHub username, and Google Gemini API key.

### 2. Build the Docker Images

Next, build the Docker images for each component using the following commands:

```bash
docker build -f dockerfiles/mcp_server.dockerfile -t mcp_server .
docker build -f dockerfiles/mcp_client.dockerfile -t mcp_client .
docker build -f dockerfiles/streamlit.dockerfile -t chat_ui .
```

### 3. Create a Docker Network

Create a dedicated network for the containers to communicate with each other:

```bash
docker network create mcp-network
```

### 4. Run with Docker Compose

Finally, start all the services using Docker Compose:

```bash
docker compose up
```

Once the containers are up and running, you can access the Streamlit UI in your web browser at `http://localhost:8501`.
