---
name: dst-racing-tools
description: Use the Dirt Slingin' Tech (DST) MCP tools to get exact dirt and circle-track setup numbers instead of guessing. Use when a person gives corner scale weights (cross weight, wedge, rear bite), ring and pinion or quick-change gears (final drive, rear end ratio), tire rollout, mph or RPM, or asks which USRA classes DST holds rule data for. USRA body-dimension and rulebook tools are not available yet. Covers units, status and provenance labels, and naming the rulebook season.
license: Apache-2.0 (this skill file only; see NOTICE)
compatibility: Needs the DST MCP server connected (endpoint https://mcp.dirtslingintech.com/mcp, Streamable HTTP, no sign-in). Not affiliated with USRA.
metadata:
  server: dirt-slingin-tech-public
  server-version: "0.1.0"
---

# Dirt Track Setup Calculators (DST)

The DST MCP server is free, read-only and needs no sign-in. Use it when the question matches
one of its tools; ignore it otherwise. It does not give setup or handling advice, and it is
not affiliated with USRA. It lists the classes DST holds USRA rule data for (2026 season held,
2027 in preparation).

## Which tool

At launch the server has five read-only tools. Two more (USRA body dimensions and rulebook
lookup) are coming once USRA permission is in place; do not call or promise them, and if
the person asks a rule or dimension question, say those tools are not available yet and
send them to the sanction's current rulebook and tech officials.

| question | tool |
|---|---|
| which sanctions/classes/seasons DST holds rule data for | `list_rule_classes` |
| final drive ratio from ring and pinion, transmission, quick-change | `calculate_gear_ratio` |
| RPM, mph or overall ratio from the other two and tire size | `calculate_gear_speed_rpm` |
| four corner weights | `calculate_cross_weight` |
| left-rear bite from rear corner weights | `calculate_rear_bite` |

## Passing inputs

- Pass the number and unit the person gave. Weights take `unit` `lb` or `kg` for all
  corners together; do not convert silently. Speed is mph, tire size inches.
- Do not invent missing inputs. If the person has not given a tire size, corner weight or
  gear, ask. Do not assume a tire size.
- Slugs from `list_rule_classes` are lower case with hyphens, such as `stock-car` and `b-mod`.
- A bare-frame or custom build is not a factory car; if a rule assumes a factory part, tell
  the person and let them check the rulebook.

## Reading results

1. If the call returned `isError: true`, the arguments were rejected. Read the text, fix them
   and retry once. Do not report it as an answer.
2. Read `status`:
   - `ok`: use it.
   - `insufficient_information`: read `missing_information`, ask the person for it. Report no
     number.
   - `not_found`: say DST has no data for that class, season or item. Do not substitute
     another class or season.
3. Read `limitations` and `assumptions` and mention the ones that change how the person
   should use the number (for example, tire growth ignored).
4. Read `provenance[].kind`: `engineering_formula` and `dst_definition` are arithmetic or DST's
   convention (for example bite = left rear minus right rear, which other shops may define
   differently). If a result is labelled `dst_summary_of_official_rule` or
   `documented_rulebook_conflict`, say it is a summary or an unresolved conflict and point to
   the sanction's tech official.

## Writing the answer

- Keep the units from the tool. Do not drop `lb`, `kg`, `mph`, `%`.
- Name the season. DST holds the 2026 USRA season and is preparing 2027; say "2026" when you
  mention rule data, and do not apply a 2026 answer to another season.
- Credit the source: calculators are DST's (`attribution` field). Say DST is unofficial and
  not affiliated with USRA, and that the sanction's rulebook governs.
- Do not use a DST result to answer a question it does not cover. Use other sources for
  those, and say which source each figure comes from.
- Do not recommend a cross weight, gear, spring or setup from these tools; they only
  compute what the given numbers imply.

## Safety

Safety equipment, roll cage, fuel, belts, helmets and similar rules are not covered by the
launch tools. Do not tell anyone something is legal or safe; send them to the sanction's
current rulebook and tech officials. Mechanical safety outranks speed, weight or any setup
figure. If a setup would be unsafe, say so first.

More: https://dirtslingintech.com/developers (docs), /developers/terms, /developers/privacy.
