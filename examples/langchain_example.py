"""LangChain / LangGraph agent using the DST MCP server (calculators only).

    pip install langchain-mcp-adapters langchain langchain-openai
    export OPENAI_API_KEY=...        # or use any other chat model; DST needs no key
    python langchain_example.py [url]
"""
import asyncio
import sys

from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

URL = sys.argv[1] if len(sys.argv) > 1 else "https://mcp.dirtslingintech.com/mcp"


async def main() -> None:
    client = MultiServerMCPClient({"dst-racing": {"transport": "http", "url": URL}})
    tools = await client.get_tools()
    print("tools:", [t.name for t in tools])
    agent = create_agent("openai:gpt-4.1", tools)
    out = await agent.ainvoke(
        {"messages": "Corner weights LF 560, RF 640, LR 480, RR 520 lb. What is my cross weight percent?"}
    )
    print(out["messages"][-1].content)


asyncio.run(main())
