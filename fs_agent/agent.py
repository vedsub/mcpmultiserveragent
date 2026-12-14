# fs_agent/agent.py
from google.adk.agents import Agent
from .toolset import make_fs_toolset , READ_ONLY_TOOLS

root_agent = Agent(
    name='fs_agent',
    model='gemini-2.5-flash',
    description='Reads and manages files inside a sandbox folder.',
    instruction='You help the user with files in the sandbox folder. Use the file tools; never guess file contents.',
    tools=[make_fs_toolset(tool_filter=READ_ONLY_TOOLS)],
)