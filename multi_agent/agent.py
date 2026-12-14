# multi_agent/agent.py
from google.adk.agents import Agent
from fs_agent.toolset import make_fs_toolset, READ_ONLY_TOOLS as FS_READ
from github_agent.toolset import make_github_toolset, READ_ONLY_TOOLS as GH_READ

root_agent = Agent(
    name='multi_agent',
    model='gemini-2.5-flash',
    description='Works with local sandbox files and GitHub repositories.',
    instruction='''You can read local sandbox files and read GitHub repositories.
When asked to compare local notes with GitHub, read both sources first, then answer.
Never claim a file or issue exists without reading it. Mention which source each fact came from.''',
    tools=[make_fs_toolset(tool_filter=FS_READ), make_github_toolset(tool_filter=GH_READ)],
)