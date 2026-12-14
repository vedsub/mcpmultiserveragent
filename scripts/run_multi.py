# scripts/run_multi.py
import asyncio
from dotenv import load_dotenv

load_dotenv('multi_agent/.env')
from google.adk.runners import Runner  # noqa: E402
from google.adk.sessions import InMemorySessionService  # noqa: E402
from google.genai import types  # noqa: E402
from multi_agent.agent import root_agent  # noqa: E402


async def main():
    svc = InMemorySessionService()
    await svc.create_session(app_name='mcp', user_id='u', session_id='s')
    runner = Runner(agent=root_agent, app_name='mcp', session_service=svc)
    try:
        msg = types.Content(role='user', parts=[types.Part(text='Summarise todo.md and notes.txt')])
        async for ev in runner.run_async(user_id='u', session_id='s', new_message=msg):
            if ev.is_final_response() and ev.content and ev.content.parts:
                print(ev.content.parts[0].text)
    finally:
        for tool in root_agent.tools:
            await tool.close()

asyncio.run(main())