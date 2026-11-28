# Changelog

## 0.2.0 - 2026-11-28

- Server version 0.2.0: 12 tools (was 5). New: `plan_weight_move`, `plan_cross_weight_change`, `calculate_wheel_rate`,
  `calculate_stagger`, `convert_toe_measurement`, `calculate_cold_tire_pressure`, `compare_gear_options`.
- Calculator results can be shown as a small result card in clients that render MCP Apps UI; other clients get the same data
  as text and structured JSON.
- `docs/tools.json` and `docs/tools.md` regenerated from the launch configuration (12 tools; the two rules tools are off).
- README: example prompts for the new tools and connect steps for ChatGPT, Claude, Gemini, Grok, Cursor and VS Code.
- `server.json`: version 0.2.0, broader description, icon entry. Agent Skill covers all 12 tools.

## Unreleased

- Apache-2.0 `LICENSE` and `NOTICE` added (original integration code and docs only); examples for TypeScript, curl, Cursor, VS Code,
  Claude Code and Desktop, OpenAI Agents SDK and LangChain; stricter forbidden-content check; CI workflow.

- Initial public integration kit prepared 2026-11-27: README with connect instructions, tool reference generated from the
  server's `tools/list` (version 0.1.0), Python example, Agent Skill, registry `server.json`, security and license notes.
- Server version 0.1.0 was built and tested before launch (superseded by 0.2.0 above).
