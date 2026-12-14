# scripts/list_tools.py
import asyncio
import sys
from dotenv import load_dotenv

load_dotenv()


async def main(which: str):
    if which == 'fs':
        from fs_agent.toolset import make_fs_toolset
        toolset = make_fs_toolset()
    else:
        from github_agent.toolset import make_github_toolset
        toolset = make_github_toolset()
    try:
        tools = await toolset.get_tools()
        print(f'{len(tools)} tools:')
        for t in tools:
            print(' -', t.name)
    finally:
        await toolset.close()

asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else 'fs'))