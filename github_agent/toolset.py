# github_agent/toolset.py
import os
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

GITHUB_MCP_URL = 'https://api.githubcopilot.com/mcp/'


def make_github_toolset(tool_filter=None) -> McpToolset:
    return McpToolset(
        connection_params=StreamableHTTPConnectionParams(
            url=GITHUB_MCP_URL,
            headers={'Authorization': 'Bearer ' + os.environ['GITHUB_PAT']},
        ),
        tool_filter=tool_filter,
    )
    
# github_agent/toolset.py  (ADD)
READ_ONLY_TOOLS = ['get_me', 'search_repositories', 'get_file_contents', 'list_issues',
                   'list_commits', 'list_pull_requests', 'search_code']