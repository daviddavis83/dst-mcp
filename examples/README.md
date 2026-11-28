# Examples

All examples use only the calculators and `list_rule_classes` (12 tools in server version 0.2.0; the examples call a few of them).
The public endpoint is `https://mcp.dirtslingintech.com/mcp`; each script takes a URL argument so you can point it at a local copy.

## Python (`python_client.py`)
Official `mcp` client. Lists tools, calls two calculators and `list_rule_classes`, checks `is_error` and `status`.

    pip install mcp==2.3.0 && python python_client.py --url https://mcp.dirtslingintech.com/mcp

## TypeScript (`typescript_client.mjs`)
Official `@modelcontextprotocol/client` v2 (the v1 package `@modelcontextprotocol/sdk` is the older line). Node 20+.

    npm install && node typescript_client.mjs https://mcp.dirtslingintech.com/mcp

## curl (`curl_jsonrpc.sh`)
Raw JSON-RPC: initialize, tools/list, one tools/call. The server needs no session id.

    ./curl_jsonrpc.sh https://mcp.dirtslingintech.com/mcp

## Claude Code, Cursor, VS Code, Claude Desktop (`*.json`)
Drop-in config entries named `dst-racing`. Claude Desktop's own config file only starts local commands, so
`claude_desktop_config.json` bridges with the third-party `mcp-remote` package; the Connectors screen needs no file.

    claude mcp add --transport http dst-racing https://mcp.dirtslingintech.com/mcp

## OpenAI Agents SDK (`openai_agents_example.py`)
Agent with `MCPServerStreamableHttp`. Needs your own `OPENAI_API_KEY`.

    pip install openai-agents && python openai_agents_example.py

## LangChain / LangGraph (`langchain_example.py`)
`MultiServerMCPClient` (transport `http`) feeding `create_agent`. Needs a chat-model key of your choice.

    pip install langchain-mcp-adapters langchain langchain-openai && python langchain_example.py

## Tested
Python, TypeScript and curl were run against a local copy of the server (version 0.1.0). The OpenAI Agents and LangChain examples
were checked up to tool discovery and one tool call over MCP against the local server; the model step was not run (no API key).
The Claude Code, Cursor, VS Code and Claude Desktop configs follow each product's documentation and were not run.
