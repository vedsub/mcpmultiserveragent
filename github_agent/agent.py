# github_agent/agent.py
from google.adk.agents import Agent
from .toolset import make_github_toolset  ,READ_ONLY_TOOLS

root_agent = Agent(
    name='github_agent',
    model='gemini-2.5-flash',
    description='Answers questions about GitHub repositories, issues and pull requests.',
    instruction='Use the GitHub tools to answer. Never invent repository data. Ask for the owner and repo name if missing.',
    tools=[make_github_toolset(tool_filter=READ_ONLY_TOOLS)], )
