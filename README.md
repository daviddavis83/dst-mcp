# Dirt Track Setup Calculators (Dirt Slingin' Tech) (MCP)

Give your AI agent dirt-track racing math it can cite: gear ratio, RPM and speed from tire size, cross weight and rear bite,
ballast moves, wedge changes, spring and wheel rate, tire stagger, toe, cold tire pressure and gear comparison, each result
labelled with its formula, assumptions and limits. Free, read-only, no account, no API key, nothing you send is stored. A
[Model Context Protocol](https://modelcontextprotocol.io) server from [Dirt Slingin' Tech](https://dirtslingintech.com).
Version 0.2.0 (2026-11-28): 12 tools.

> This repository is the public integration kit (docs, examples, Agent Skill, registry entry). It does not contain the server's
> source code or its rule data. Every example here also runs against a local copy of the server (pass the URL as an argument).

- Endpoint: `https://mcp.dirtslingintech.com/mcp` (Streamable HTTP, no authentication)
- Registry name: `com.dirtslingintech/racing-tools`
- Terms of use: <https://dirtslingintech.com/developers/terms>
- Not affiliated with USRA. See [Provenance](#provenance-and-attribution).

## What an agent can do

- Work out a final drive ratio from ring and pinion, transmission gear and quick-change spurs.
- Solve RPM, mph or overall ratio from tire rollout or diameter, and compare up to 8 gear and tire setups side by side.
- Turn four corner weights into cross weight and front/rear/left/right percentages; compute left-rear bite (LR minus RR).
- Predict corner weights after moving ballast, and work out the wedge pounds needed to reach a cross weight target.
- Convert between spring rate, wheel rate and motion ratio, and combine springs in series or parallel.
- Work out front and rear tire stagger from circumference, rollout or diameter.
- Convert a tape measurement of toe to total toe, per-wheel toe and degrees.
- Estimate the cold tire pressure for a hot target (or the hot pressure from a cold set).
- List which sanctions and classes DST holds data for (`list_rule_classes`).
- Show the result of the calculators as a small card in clients that render MCP Apps UI (clients without it get the same data as text and JSON).

## Tools

12 tools, all read-only. `get_body_dimensions` and `lookup_rulebook` exist in the server code but are switched off in the live
service pending permission, so they are not listed in [docs/tools.md](docs/tools.md); do not build on them.

| tool | use |
|---|---|
| `calculate_gear_ratio` | final drive ratio, including quick-change spurs |
| `calculate_gear_speed_rpm` | RPM, mph or overall ratio from tire size |
| `compare_gear_options` | RPM per setup per speed for up to 8 gear and tire setups |
| `calculate_cross_weight` | cross weight and front/rear/left/right percentages |
| `calculate_rear_bite` | left-rear bite (LR minus RR) |
| `plan_weight_move` | corner weights after moving ballast, or the mass needed for a target percent |
| `plan_cross_weight_change` | wedge pounds needed to reach a cross weight target |
| `calculate_wheel_rate` | spring rate, wheel rate, motion ratio, series/parallel springs, unit conversion |
| `calculate_stagger` | front and rear stagger from circumference, rollout or diameter |
| `convert_toe_measurement` | total toe, per-wheel toe and angle from tape measurements |
| `calculate_cold_tire_pressure` | cold pressure for a hot target, or the reverse |
| `list_rule_classes` | which sanctions and classes are held |

Argument reference: [docs/tools.md](docs/tools.md). Every result carries `status`, `provenance`, `assumptions`, `limitations`,
`missing_information` and `attribution`. A `status` other than `ok` is not an answer. The tools compute what the numbers you
give imply; they do not recommend a setup, a target or a part, and results are planning numbers to confirm on the scales or gauge.

## Example prompts

- "I run a 4.86 ring and pinion, a 1.00 transmission and quick-change 30/28. What's my final drive?" (`calculate_gear_ratio`)
- "LF 600, RF 650, LR 590, RR 640 lb. What's my cross weight?" (`calculate_cross_weight`)
- "Move 50 lb from the right rear to the left rear on those corner weights; what does that do?" (`plan_weight_move`)
- "How many pounds of wedge to go from 50.67% cross to 50%?" (`plan_cross_weight_change`)
- "What's the wheel rate of a 500 lb/in spring at 0.65 motion ratio?" (`calculate_wheel_rate`)
- "RR is 88.5 inches around and LR is 85 inches: what's my rear stagger?" (`calculate_stagger`)
- "I measured 60.25 in at the front and 60.5 in at the rear of the front tires, 26 inches apart: what's my toe?" (`convert_toe_measurement`)
- "What cold pressure gets 14 psi hot if the air goes from 70 to 120 F?" (`calculate_cold_tire_pressure`)
- "Compare a 4.86 and a 5.13 at 60, 90 and 110 mph on 85 inch tires." (`compare_gear_options`, after `calculate_gear_ratio`)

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

See [examples/README.md](examples/README.md) for what was tested.

Chat apps (steps vary by plan and app version; check the app's own help if a menu is missing):

- **ChatGPT**: add a custom MCP server from Plugins, then `+`, then Add custom MCP server (on plans that allow custom MCP
  servers), and paste the endpoint URL. A listing in the ChatGPT app directory is planned; it is not live yet.
- **Claude** (claude.ai, Desktop): Settings, Connectors, Add custom connector, paste the URL.
- **Gemini**: Settings, Connected Apps, Add a custom app, paste the URL (US, personal Google accounts).
- **Grok**: on grok.com, Connectors, New Connector, Custom, paste the URL.
- **Cursor** and **VS Code**: see the table above.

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

- Description: `Free read-only MCP server for dirt-track racing: setup calculators for AI agents: gear ratio, RPM, cross weight, ballast, stagger, springs, toe, tire pressure. Integration examples for Claude, ChatGPT, Gemini, Grok, Cursor, VS Code, OpenAI Agents SDK, LangChain.`
- Website: `https://dirtslingintech.com/developers`
- Topics: `mcp`, `mcp-server`, `model-context-protocol`, `motorsport`, `racing`, `dirt-track`, `ai-agents`, `claude`, `agent-skills`

## Maintainers

`scripts/check_forbidden.py` must pass before every commit (CI runs it): it fails on server imports, rule data files, PDFs,
images, long verbatim-looking passages, secrets and private references. `scripts/gen_tools_reference.py` regenerates
`docs/tools.md` from `docs/tools.json`.
