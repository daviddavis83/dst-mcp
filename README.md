# Dirt Track Setup Calculators (Dirt Slingin' Tech) (MCP)

Give your AI agent dirt-track racing math it can cite: final drive ratio, speed and RPM from tire size, cross weight, and
left-rear bite, each result labelled with its formula, assumptions and limits. Free, read-only, no account, no API key,
nothing you send is stored. A [Model Context Protocol](https://modelcontextprotocol.io) server from
[Dirt Slingin' Tech](https://dirtslingintech.com).

> **Status: not live yet.** The endpoint below is the planned address; calls to it will fail until DST announces launch. Every
> example here also runs against a local copy of the server (pass the URL as an argument). This repository is the public
> integration kit (docs, examples, Agent Skill, registry entry). It does not contain the server's source code or its rule data.

- Endpoint: `https://mcp.dirtslingintech.com/mcp` (Streamable HTTP, no authentication)
- Registry name: `com.dirtslingintech/racing-tools`
- Terms of use: <https://dirtslingintech.com/developers/terms>
- Not affiliated with USRA. See [Provenance](#provenance-and-attribution).

## What an agent can do

- Work out a final drive ratio from ring and pinion, transmission gear and quick-change spurs.
- Solve RPM, mph or overall ratio from tire rollout or diameter.
- Turn four corner weights into cross weight and front/rear/left/right percentages.
- Compute left-rear bite (LR minus RR).
- List which sanctions and classes DST holds data for (`list_rule_classes`).

## Tools

Enabled at launch: the four calculators and `list_rule_classes`. `get_body_dimensions` and `lookup_rulebook` exist in the server
and in [docs/tools.md](docs/tools.md) but are switched off pending licensing; do not build on them yet.

| tool | use | at launch |
|---|---|---|
| `calculate_gear_ratio` | final drive ratio, including quick-change spurs | on |
| `calculate_gear_speed_rpm` | RPM, mph or overall ratio from tire size | on |
| `calculate_cross_weight` | cross weight and front/rear/left/right percentages | on |
| `calculate_rear_bite` | left-rear bite (LR minus RR) | on |
| `list_rule_classes` | which sanctions and classes are held | on |
| `get_body_dimensions` | body and chassis limits with rule numbers | off |
| `lookup_rulebook` | plain-language rule summaries with rule numbers | off |

Argument reference: [docs/tools.md](docs/tools.md). Every result carries `status`, `provenance`, `assumptions`, `limitations`,
`missing_information` and `attribution`. A `status` other than `ok` is not an answer.

## Install, one line per client

| client | how | example file |
|---|---|---|
| Claude Code | `claude mcp add --transport http dst-racing https://mcp.dirtslingintech.com/mcp` | [claude_code.mcp.json](examples/claude_code.mcp.json) |
| Claude (claude.ai, Desktop) | Settings, Connectors, Add custom connector, paste the URL | [claude_desktop_config.json](examples/claude_desktop_config.json) (config-file route via `mcp-remote`) |
| Cursor | add the entry to `~/.cursor/mcp.json` or `.cursor/mcp.json` | [cursor.mcp.json](examples/cursor.mcp.json) |
| VS Code | Command Palette, `MCP: Add Server`, HTTP; or `.vscode/mcp.json` | [vscode.mcp.json](examples/vscode.mcp.json) |
| Python | `pip install mcp==2.3.0`, run the script | [python_client.py](examples/python_client.py) |
| TypeScript | `npm install @modelcontextprotocol/client@2.4.0`, run the script | [typescript_client.mjs](examples/typescript_client.mjs) |
| OpenAI Agents SDK | `pip install openai-agents` | [openai_agents_example.py](examples/openai_agents_example.py) |
| LangChain / LangGraph | `pip install langchain-mcp-adapters langchain` | [langchain_example.py](examples/langchain_example.py) |
| curl | `./examples/curl_jsonrpc.sh` (needs `jq`) | [curl_jsonrpc.sh](examples/curl_jsonrpc.sh) |
| MCP Inspector | `npx @modelcontextprotocol/inspector --cli https://mcp.dirtslingintech.com/mcp --transport http --method tools/list` | none |

See [examples/README.md](examples/README.md) for what was tested. ChatGPT: developer mode, add a remote MCP server with the URL
(depends on plan and workspace policy).

Browsers: requests carrying an `Origin` header are refused unless allowlisted, so this is for agents and backends, not for
calls from web pages.

## Agent Skill

[skill/dst-racing-tools](skill/dst-racing-tools/SKILL.md) is an [Agent Skill](https://agentskills.io) telling an agent when to
call these tools, how to pass units, and how to cite the provenance labels. Copy the folder into your client's skills directory.

## Provenance and attribution

Results are unofficial Dirt Slingin' Tech calculations and summaries; the sanction's current rulebook and tech officials decide.
Keep the `attribution` field with any answer you show a person. DST is **not affiliated with, endorsed by or sponsored by USRA**.
USRA names and rules belong to their owners; this repository contains none of that material and grants no rights in it
(see [NOTICE](NOTICE)).

## Limits (defaults; production values may differ)

About 120 requests per minute per address; 64 KiB request, 256 KiB response, 5 s per tool run. Back off on HTTP 429 and 503.

## Privacy

No accounts. Tool arguments are not stored or logged. Only aggregate counters are kept. Privacy policy:
https://dirtslingintech.com/developers/privacy . Terms: https://dirtslingintech.com/developers/terms .

## Support and security

Integration problems (docs, examples, the skill): use this repository's issue tracker. Security reports: [SECURITY.md](SECURITY.md).

## License

Apache License 2.0 for the original integration code and documentation in this repository only: see [LICENSE](LICENSE) and
[NOTICE](NOTICE). It does not cover the DST server (not published), its rule data, third-party names or rules (USRA and others),
or the DST name and marks. Output from the live service is governed by the [service terms](https://dirtslingintech.com/developers/terms).

## Suggested GitHub settings (for maintainers)

- Description: `Free read-only MCP server for dirt-track racing: gear ratio, RPM/speed, cross weight and rear bite calculators for AI agents. Integration examples for Claude, Cursor, VS Code, OpenAI Agents SDK, LangChain.`
- Website: `https://dirtslingintech.com/developers`
- Topics: `mcp`, `mcp-server`, `model-context-protocol`, `motorsport`, `racing`, `dirt-track`, `ai-agents`, `claude`, `agent-skills`

## Maintainers

`scripts/check_forbidden.py` must pass before every commit (CI runs it): it fails on server imports, rule data files, PDFs,
images, long verbatim-looking passages, secrets and private references. `scripts/gen_tools_reference.py` regenerates
`docs/tools.md` from `docs/tools.json`.
