# Tool reference

Generated from `docs/tools.json` (a `tools/list` result captured 2026-11-27 from a local copy of the server, version 0.1.0).
Do not edit by hand: run `python scripts/gen_tools_reference.py`. The live server's `tools/list` is authoritative.

5 tools. All are read-only, idempotent and closed-world.

## list_rule_classes

**Which USRA race classes and seasons are covered**

List which sanctioning bodies, seasons and dirt-track classes (for example USRA Modified, Late Model, Stock Car, B-Mod, Hobby Stock) Dirt Slingin' Tech holds structured rule data for: one row per class per season with the rulebook revision and its season_status ('current' = newest season the sanction publishes, 'historical' = older, 'superseded' = DST holds only an older season than the newest published). Use it to answer 'which classes or seasons do you cover'. It returns names only, no rules or measurements. Do not use it for rules themselves or for setup advice. The first text line names the seasons held.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `sanction` | string (optional) | no | Optional sanction slug filter, e.g. 'usra'. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## calculate_gear_ratio

**Final drive gear ratio (rear end, quick change)**

Final drive (rear end) gear ratio for a dirt or circle-track race car. Give the ring and pinion ratio (for example 4.86) and, for a quick change, the two spur gear tooth counts; optionally the transmission gear (1.0 = direct drive). Returns the quick-change spur ratio, rear end ratio, transmission ratio and final drive ratio separately. Use for 'what is my final drive', 'what rear end ratio does this quick change gear set give', 'quick change gear ratio'. Do not use it to pick a gear for a track or to check class legality. To turn a ratio into RPM or mph, use calculate_gear_speed_rpm.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `ring_and_pinion` | number | yes | Ring and pinion (rear end) ratio, e.g. 4.86. (minimum=1.5, maximum=10) |
| `transmission_ratio` | number | no | Transmission gear ratio in use; 1.0 for direct drive, e.g. 1.0 or 1.28. (minimum=0.5, maximum=4) |
| `quick_change_driving_teeth` | integer (optional) | no | Tooth count of the quick-change spur gear on the input shaft (the one turned by the driveshaft), e.g. 30. Give with quick_change_driven_teeth. |
| `quick_change_driven_teeth` | integer (optional) | no | Tooth count of the quick-change spur gear on the pinion shaft, e.g. 32. Give with quick_change_driving_teeth. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## calculate_gear_speed_rpm

**RPM and mph for a gear ratio and tire rollout**

Solve one unknown for a race car from the other two plus tire size: engine RPM at a given mph, mph at a given RPM, or the overall gear ratio that gives an RPM at a speed. Tire size is rollout (circumference, inches) or tire diameter. Use for 'what RPM will I turn at 90 mph with a 4.86 and 85 inch rollout', 'top speed at 7000 RPM', 'what final drive for 7000 RPM at 90 mph'. gear_ratio is the overall ratio from engine to wheel (see calculate_gear_ratio). Assumes no tire growth or slip. Do not use without a tire size: ask the user for rollout or diameter.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `solve_for` | one of `rpm`, `speed_mph`, `gear_ratio` | yes | Which value to compute; give the other two of rpm, speed_mph and gear_ratio. |
| `rpm` | number (optional) | no | Engine RPM, e.g. 7000. Leave out when solving for rpm. |
| `speed_mph` | number (optional) | no | Road speed in miles per hour, e.g. 90. Leave out when solving for speed_mph. |
| `gear_ratio` | number (optional) | no | Overall ratio from engine to wheel (final drive ratio), e.g. 4.86. Leave out when solving for gear_ratio. |
| `tire_circumference_in` | number (optional) | no | Tire rollout: distance the tire travels in one turn, in inches, e.g. 85. Give this or tire_diameter_in. |
| `tire_diameter_in` | number (optional) | no | Tire diameter in inches, e.g. 27. Give this or tire_circumference_in, not both. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## calculate_cross_weight

**Cross weight (wedge) percent from corner weights**

Cross weight percent, also called wedge or diagonal percentage, from the four corner scale weights of a race car (LF, RF, LR, RR, same unit): (RF + LR) / total. Also returns total weight and front, rear, left and right weight percent. Use whenever the user gives corner weights or asks 'what is my cross weight' or 'what is my wedge'. Do not use to recommend a target cross weight, springs or adjustments; DST does not publish one. For left rear minus right rear, use calculate_rear_bite.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `lf` | number | yes | Left-front corner scale weight in the chosen unit, e.g. 620. (minimum=0, maximum=10000) |
| `rf` | number | yes | Right-front corner scale weight in the chosen unit, e.g. 540. (minimum=0, maximum=10000) |
| `lr` | number | yes | Left-rear corner scale weight in the chosen unit, e.g. 650. (minimum=0, maximum=10000) |
| `rr` | number | yes | Right-rear corner scale weight in the chosen unit, e.g. 600. (minimum=0, maximum=10000) |
| `unit` | one of `lb`, `kg` | yes | Unit of every corner weight you give: 'lb' (pounds) or 'kg'. Use one unit for all. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## calculate_rear_bite

**Rear bite: left rear minus right rear weight**

Left-rear bite as Dirt Slingin' Tech defines it: left rear (LR) corner scale weight minus right rear (RR), in lb or kg, positive when the left rear is heavier. Use when a user asks for rear bite or 'left rear bite' from scale weights. Other shops define bite differently (for example by spring preload or rear percent); do not use this for those, or to suggest a bite target. For cross weight use calculate_cross_weight.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `lr` | number | yes | Left-rear corner scale weight in the chosen unit, e.g. 650. (minimum=0, maximum=10000) |
| `rr` | number | yes | Right-rear corner scale weight in the chosen unit, e.g. 600. (minimum=0, maximum=10000) |
| `unit` | one of `lb`, `kg` | yes | Unit of every corner weight you give: 'lb' (pounds) or 'kg'. Use one unit for all. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).
