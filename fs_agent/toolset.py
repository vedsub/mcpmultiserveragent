# fs_agent/toolset.py
from pathlib import Path
from mcp import StdioServerParameters
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams

SANDBOX = str(Path(__file__).resolve().parents[1] / 'sandbox')


def make_fs_toolset(tool_filter=None) -> McpToolset:
    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command='npx',
                args=['-y', '@modelcontextprotocol/server-filesystem', SANDBOX],
            ),
            timeout=30,
        ),
        tool_filter=tool_filter,
    )
    
# fs_agent/toolset.py  (ADD)
READ_ONLY_TOOLS = ['read_text_file', 'read_file', 'list_directory', 'search_files', 'get_file_info']