---
name: dst-racing-tools
description: Use the Dirt Slingin' Tech (DST) MCP tools for exact dirt and circle-track setup numbers. Use when a person gives corner weights (cross weight, wedge, rear bite, ballast), gears or tire rollout (final drive, RPM, mph), spring or motion ratio, tire sizes (stagger), a toe measurement, or tire pressure, or asks which USRA classes DST holds. USRA body and rulebook tools are not available.
license: Apache-2.0 (this skill file only; see NOTICE)
compatibility: Needs the DST MCP server connected (endpoint https://mcp.dirtslingintech.com/mcp, Streamable HTTP, no sign-in). Not affiliated with USRA.
metadata:
  server: dirt-slingin-tech-public
  server-version: "0.2.0"
---

# Dirt Track Setup Calculators (DST)

The DST MCP server is free, read-only and needs no sign-in. Use it when the question matches
one of its tools; ignore it otherwise. It does not give setup or handling advice, and it is
not affiliated with USRA. It lists the classes DST holds USRA rule data for (2026 season held,
2027 in preparation).

## Which tool

The server has 12 read-only tools. Two more exist in the code (USRA body dimensions and rulebook lookup) but are switched
off; do not call or promise them, and if the person asks a rule or dimension question, say those tools are not available
and send them to the sanction's current rulebook and tech officials.

| question | tool |
|---|---|
| which sanctions/classes/seasons DST holds rule data for | `list_rule_classes` |
| final drive ratio from ring and pinion, transmission, quick-change | `calculate_gear_ratio` |
| one RPM, mph or overall ratio from the other two and tire size | `calculate_gear_speed_rpm` |
| several gear and tire setups side by side at several speeds, or speed at the rev limit | `compare_gear_options` |
| cross weight (wedge) and percentages from four corner weights | `calculate_cross_weight` |
| left-rear bite from rear corner weights | `calculate_rear_bite` |
| corner weights after moving ballast, or mass to reach a target percent | `plan_weight_move` |
| wedge pounds to reach a cross weight target (and optional jack-bolt turns) | `plan_cross_weight_change` |
| spring rate vs wheel rate, motion ratio, springs in series or parallel, lb/in to N/mm | `calculate_wheel_rate` |
| front and rear stagger from tire circumference, rollout or diameter | `calculate_stagger` |
| toe from a tape measurement: total, per wheel, degrees | `convert_toe_measurement` |
| cold pressure for a hot target, or hot from cold | `calculate_cold_tire_pressure` |

Chains: get `final_drive_ratio` from `calculate_gear_ratio`, then pass it to `compare_gear_options` or
`calculate_gear_speed_rpm`. Get current cross weight from `calculate_cross_weight` before `plan_cross_weight_change`;
use `plan_weight_move` when the change is ballast, not wedge. Each tool's own description says when not to use it.

## Passing inputs

- Pass the number and unit the person gave. Weights take `unit` `lb` or `kg` for all
  corners together; do not convert silently. Speed is mph, tire size inches. Fractions
  (1/4 inch) become decimals first (0.25). In `plan_weight_move`, positions are inches behind
  the front axle (x) and right of centerline (y, negative is left). For toe, say what
  diameter the two tape points are apart. Say which direction a motion ratio is measured
  (spring travel per wheel travel).
- Do not invent missing inputs. If the person has not given a tire size, corner weight or
  gear, ask. Do not assume a tire size.
- Slugs from `list_rule_classes` are lower case with hyphens, such as `stock-car` and `b-mod`.
- A bare-frame or custom build is not a factory car; if a rule assumes a factory part, tell
  the person and let them check the rulebook.
- Hot tire pressure and hot air temperature are estimates; if the person logged their own
  pressure rise, pass it as `measured_rise`.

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
   should use the number (for example, tire growth ignored, or that wedge and ballast results are planning estimates to confirm on scales).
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
- Do not recommend a cross weight, gear, spring, stagger, toe or tire pressure from these
  tools; they only compute what the given numbers imply. Tire pressure and stagger limits
  belong to the tire maker and the class rules.

## Safety

Safety equipment, roll cage, fuel, belts, helmets and similar rules are not covered by these tools. Do not tell anyone something is legal or safe; send them to the sanction's
current rulebook and tech officials. Mechanical safety outranks speed, weight or any setup
figure. If a setup would be unsafe, say so first.

More: https://dirtslingintech.com/developers (docs), /developers/terms, /developers/privacy.
