"""OpenAI Agents SDK using the DST MCP server (calculators only).

    pip install openai-agents
    export OPENAI_API_KEY=...        # your own key; DST needs none
    python openai_agents_example.py [url]
"""
import asyncio
import sys

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

URL = sys.argv[1] if len(sys.argv) > 1 else "https://mcp.dirtslingintech.com/mcp"


async def main() -> None:
    async with MCPServerStreamableHttp(
        name="dst-racing", params={"url": URL, "timeout": 10}, cache_tools_list=True
    ) as server:
        agent = Agent(
            name="Crew chief",
            instructions="Use the DST tools for racing math. Quote each result's status and attribution.",
            mcp_servers=[server],
        )
        result = await Runner.run(
            agent, "I run a 4.86 ring and pinion in direct drive. What is my final drive ratio?"
        )
        print(result.final_output)


asyncio.run(main())
