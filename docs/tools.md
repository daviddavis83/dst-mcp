# Tool reference

Generated from `docs/tools.json` (a `tools/list` result captured 2026-11-28 from a local copy of the server, version 0.2.0, launch configuration: the two rules tools are switched off and not listed).
Do not edit by hand: run `python scripts/gen_tools_reference.py`. The live server's `tools/list` is authoritative.

12 tools. All are read-only, idempotent and closed-world.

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

## plan_weight_move

**Predict corner weights after moving ballast**

Use this when a racer asks what moving, adding or removing ballast does to corner weights ('move 50 lb from the right rear to the left rear', 'how much lead to get 56% left'). Give the four corner weights, wheelbase and both track widths, then up to 6 moves, or the solve_* arguments for the mass needed to reach one target percent. Positions: inches behind the front axle (x) and right of centerline (y, negative = left). Returns corners and left/right/front/rear/cross percent before and after, each corner's change and warnings. A planning estimate: confirm on scales. Do not use to recommend a setup. Cross weight alone: calculate_cross_weight; jack bolt or wedge: plan_cross_weight_change.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `unit` | one of `lb`, `kg` | yes | Unit of every corner weight and every mass you give: 'lb' (pounds) or 'kg'. Positions are always inches. |
| `lf` | number | yes | Left-front corner scale weight in the chosen unit, e.g. 780. (minimum=0, maximum=10000) |
| `rf` | number | yes | Right-front corner scale weight in the chosen unit, e.g. 640. (minimum=0, maximum=10000) |
| `lr` | number | yes | Left-rear corner scale weight in the chosen unit, e.g. 880. (minimum=0, maximum=10000) |
| `rr` | number | yes | Right-rear corner scale weight in the chosen unit, e.g. 700. (minimum=0, maximum=10000) |
| `wheelbase_in` | number | yes | Wheelbase in inches, front axle centerline to rear axle centerline, e.g. 108. (minimum=40, maximum=200) |
| `front_track_in` | number | yes | Front track in inches, tire centerline to tire centerline, e.g. 60. (minimum=30, maximum=120) |
| `rear_track_in` | number | yes | Rear track in inches, tire centerline to tire centerline, e.g. 60. (minimum=30, maximum=120) |
| `moves` | array (optional) | no | 1 to 6 ballast moves. Each: mass in the chosen unit (e.g. 50), from_x_in/from_y_in and to_x_in/to_y_in in inches (x behind the front axle; y right of centerline, negative = left). Omit from_* to add mass, to_* to remove it. Leave out when using solve_*. |
| `solve_target` | one of `left_percent`, `right_percent`, `front_percent`, `rear_percent` (optional) | no | Solve mode: which percentage to hit, e.g. 'left_percent'. Use all six solve_* arguments together. |
| `solve_target_percent` | number (optional) | no | Solve mode: the target value in percent, e.g. 56. |
| `solve_from_x_in` | number (optional) | no | Solve mode: inches behind the front axle where the mass starts, e.g. 100. |
| `solve_from_y_in` | number (optional) | no | Solve mode: inches right of the car centerline where the mass starts (negative = left), e.g. 20. |
| `solve_to_x_in` | number (optional) | no | Solve mode: inches behind the front axle where the mass ends up, e.g. 100. |
| `solve_to_y_in` | number (optional) | no | Solve mode: inches right of the car centerline where the mass ends up (negative = left), e.g. -20. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## plan_cross_weight_change

**Wedge pounds needed to reach a cross weight target**

Use this when a racer wants to reach a cross weight (wedge) percent: 'how many pounds of wedge to go from 50.67% to 50%', 'drop my cross 0.5%', 'how many jack-bolt turns'. Give the four corner weights and target_cross_percent or change_percent. Returns wedge pounds on the diagonal (positive = add to RF and LR, take from LF and RR), the new corners and cross percent before and after; left and rear percent do not change. With the racer's own measured lb_per_turn and turns_corner it estimates turns. Confirm on scales. Do not use to recommend a target cross weight. Current cross weight: calculate_cross_weight; moving ballast: plan_weight_move.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `unit` | one of `lb`, `kg` | yes | Unit of every corner weight and every mass you give: 'lb' (pounds) or 'kg'. Positions are always inches. |
| `lf` | number | yes | Left-front corner scale weight in the chosen unit, e.g. 780. (minimum=0, maximum=10000) |
| `rf` | number | yes | Right-front corner scale weight in the chosen unit, e.g. 640. (minimum=0, maximum=10000) |
| `lr` | number | yes | Left-rear corner scale weight in the chosen unit, e.g. 880. (minimum=0, maximum=10000) |
| `rr` | number | yes | Right-rear corner scale weight in the chosen unit, e.g. 700. (minimum=0, maximum=10000) |
| `target_cross_percent` | number (optional) | no | Cross weight percent you want, e.g. 50. Give this or change_percent. |
| `change_percent` | number (optional) | no | Change in cross weight in percentage points, e.g. -0.67 (negative lowers it). Give this or target_cross_percent. |
| `lb_per_turn` | number (optional) | no | Your own measured weight change at turns_corner per full jack-bolt turn, in the chosen unit, e.g. 12.5. Give with turns_corner. |
| `turns_corner` | one of `RF`, `LR`, `LF`, `RR` (optional) | no | Corner whose jack bolt you turn, e.g. 'RF'. Give with lb_per_turn. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## calculate_wheel_rate

**Wheel rate, spring rate and motion ratio math**

Use this when a racer asks about spring rate versus wheel rate: 'wheel rate of a 500 spring at 0.65 motion ratio', 'what spring gives 200 lb/in at the wheel', 'two springs in series', 'convert 500 lb/in to N/mm'. Modes: wheel_rate, spring_for_wheel_rate, combine_springs (2 to 4, series or parallel), convert_rate (lb/in, N/mm, kgf/mm) and measure_motion_ratio. Wheel rate = spring rate x motion ratio squared (spring travel per wheel travel; always state the direction). Returns all three units, the ratio both ways and the formula. Does not check coil bind or travel. Do not use to pick a spring for the user, or for corner weights (calculate_cross_weight).

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `mode` | one of `wheel_rate`, `spring_for_wheel_rate`, `combine_springs`, `convert_rate`, `measure_motion_ratio` | yes | What to calculate: wheel_rate, spring_for_wheel_rate, combine_springs, convert_rate or measure_motion_ratio. |
| `rate_unit` | one of `lb_in`, `n_mm`, `kgf_mm` | no | Unit of every rate you give: lb_in (pounds per inch), n_mm (newtons per mm) or kgf_mm. Default lb_in. |
| `spring_rate` | number (optional) | no | Spring rate in rate_unit, e.g. 500. For wheel_rate and convert_rate. |
| `wheel_rate` | number (optional) | no | Wheel rate you want, in rate_unit, e.g. 211. For spring_for_wheel_rate. |
| `motion_ratio` | number (optional) | no | Measured motion ratio, e.g. 0.65. Needs motion_ratio_definition. For wheel_rate and spring_for_wheel_rate. |
| `motion_ratio_definition` | one of `spring_travel_per_wheel_travel`, `wheel_travel_per_spring_travel` (optional) | no | Which way round motion_ratio is: spring_travel_per_wheel_travel (spring moves 0.65 in per 1 in of wheel travel) or wheel_travel_per_spring_travel. Required with motion_ratio. |
| `spring_angle_deg` | number (optional) | no | Optional spring lean from vertical in degrees, 0 to 45, e.g. 12. Multiplies the rate by cos squared of the angle; leave out if your motion ratio was measured along the spring. |
| `spring_rates` | array (optional) | no | For combine_springs: 2 to 4 spring rates in rate_unit, e.g. [500, 150]. |
| `arrangement` | one of `series`, `parallel` (optional) | no | For combine_springs: series (stacked end to end, like a tender spring) or parallel (side by side). |
| `spring_length_change` | number (optional) | no | For measure_motion_ratio: change in spring length along the spring, in length_unit, e.g. 1.3. |
| `wheel_travel` | number (optional) | no | For measure_motion_ratio: vertical wheel travel over the same move, in length_unit, e.g. 2.0. |
| `length_unit` | one of `in`, `mm` | no | Unit of spring_length_change and wheel_travel: in or mm. Default in. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## calculate_stagger

**Tire stagger from circumference, diameter or rollout**

Use this when a racer gives tire sizes and asks 'what is my rear stagger', 'what size right rear for 3.5 inches of stagger' or 'stagger in diameter'. Takes four tires (rears required, fronts optional) as circumference, rollout or diameter, in inches or mm. Returns front stagger (RF - LF) and rear stagger (RR - LR) to 2 decimals, signed, with a flag for zero or negative rear stagger, the diameter difference, and optionally the size the other rear needs for a target. With rear track and turn radius it adds a geometry-only reference, not a recommendation. Same math as the DST setup sheet. Do not use to choose a stagger or tire, or to check class tire rules.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `measurement_type` | one of `circumference`, `diameter`, `rollout` | yes | What you measured: circumference, diameter, or rollout (taken as circumference). |
| `unit` | one of `in`, `mm` | yes | Unit of the tire measurements: in or mm. |
| `lr` | number | yes | Left-rear tire measurement in the given unit, e.g. 88 (circumference, inches). (maximum=3300, exclusiveMinimum=0) |
| `rr` | number | yes | Right-rear tire measurement in the given unit, e.g. 91.5. (maximum=3300, exclusiveMinimum=0) |
| `lf` | number (optional) | no | Optional left-front tire measurement in the given unit, e.g. 86.5. |
| `rf` | number (optional) | no | Optional right-front tire measurement in the given unit, e.g. 87. Give with lf. |
| `target_rear_stagger_in` | number (optional) | no | Optional rear stagger you want, in inches (RR - LR), e.g. 3.5. Needs known_tire. |
| `known_tire` | one of `LR`, `RR` (optional) | no | Which rear tire stays as it is: LR or RR. The other is sized for the target. |
| `rear_track_in` | number (optional) | no | Optional rear track width in inches, e.g. 60. Needs turn_radius_ft. |
| `turn_radius_ft` | number (optional) | no | Optional turn radius in feet, to the rear axle centerline, e.g. 125. Needs rear_track_in. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## convert_toe_measurement

**Toe from tape measurements: total, per wheel, angle**

Use this when a racer measured the distance between the two front tires at the front and the rear and asks 'what is my toe', 'how many degrees is 1/4 inch of toe' or 'what is that toe at a 26 inch diameter'. Give front_distance, rear_distance (between the same points on both tires) and the diameter those points are apart, as numbers (convert fractions first, 1/4 = 0.25). Returns total toe (rear minus front, positive is toe-in), per-wheel toe, the angle per wheel in degrees, and optionally the same angle as inches of total toe at another diameter. Example: 1/4 in total at 30 in is 0.239 degrees per wheel. Do not use it to choose a toe setting or for alignment of a whole car's thrust angle.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `front_distance` | number | yes | Distance between the two tires measured at the FRONT of the tires, in unit, e.g. 56.5. (maximum=3600, exclusiveMinimum=0) |
| `rear_distance` | number | yes | Distance between the same points at the REAR of the tires, in unit, e.g. 56.75. (maximum=3600, exclusiveMinimum=0) |
| `measured_at_diameter_in` | number | yes | Distance in inches between the front and rear measuring points on one tire (about the tire's height), e.g. 30. (minimum=10, maximum=60) |
| `unit` | one of `in`, `mm` | no | Unit of front_distance and rear_distance: in or mm. Default in. |
| `other_diameter_in` | number (optional) | no | Optional other measuring diameter in inches, e.g. 26, to restate the toe there. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## calculate_cold_tire_pressure

**Cold tire pressure for a hot target (or the reverse)**

Use this when a racer wants the cold pressure that reaches a hot target, or the hot pressure from a cold set: 'what cold pressure gets 14 psi hot if the air goes 70 to 120 F', 'I set 11 psi cold, what will it be hot'. Uses absolute pressure and temperature at constant volume (gauge plus atmosphere, optional altitude). The hot air temperature is an estimate; if the racer has logged their own pressure rise, give measured_rise instead. Returns cold and hot gauge pressure, the rise, the absolute values used and the formula. Gives no recommended pressure and knows no tire or class limits. Do not use to choose a pressure, or for pyrometer tire temperatures.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `direction` | one of `cold_for_hot_target`, `hot_from_cold` | yes | 'cold_for_hot_target': pressure is the hot target, solve the cold set. 'hot_from_cold': pressure is the cold set, solve the hot pressure. |
| `pressure` | number | yes | The pressure you know, as gauge pressure in pressure_unit (hot target or cold set, per direction), e.g. 14. Limits: 100 psi, 690 kpa, 6.9 bar. (minimum=0, maximum=690) |
| `pressure_unit` | one of `psi`, `kpa`, `bar` | no | Unit of pressure and measured_rise: 'psi', 'kpa' or 'bar'. Default 'psi'. |
| `cold_air_temp` | number (optional) | no | Air temperature inside the tire when set cold, in temp_unit, e.g. 70. Not needed if measured_rise is given. |
| `hot_air_temp` | number (optional) | no | Estimated air temperature inside the tire when hot, in temp_unit, e.g. 120. Not needed if measured_rise is given. |
| `temp_unit` | one of `F`, `C` | no | Unit of both air temperatures: 'F' or 'C'. Default 'F'. Maximum 300 F or 150 C. |
| `altitude_ft` | number | no | Track altitude in feet above sea level, e.g. 1000. Default 0. (minimum=0, maximum=12000) |
| `measured_rise` | number (optional) | no | Gauge pressure rise from cold to hot that you logged on your own tires, in pressure_unit, e.g. 10. Replaces the temperature estimate. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).

## compare_gear_options

**Compare engine RPM for up to 8 gear and tire setups**

Use this when a racer wants to compare several rear end and tire choices side by side: 'compare a 4.86 and a 5.13 at 60, 90 and 110 mph', 'RPM for each gear at my lap speed on a 3/8 mile running 15.8 seconds', 'which of these hits 7500 RPM below 100 mph'. Get each final_drive_ratio from calculate_gear_ratio first. Returns a table of RPM per setup per speed, the change versus the first setup, speed at the rev limit and over-limit flags. It does not choose a gear and knows no engine or class RPM limits. Do not use it for one RPM or speed: use calculate_gear_speed_rpm.

Annotations: `readOnlyHint=true`, `destructiveHint=false`, `idempotentHint=true`, `openWorldHint=false`

| argument | type | required | description |
|---|---|---|---|
| `scenarios` | array | yes | 1 to 8 setups to compare. The first is the reference for the delta columns. |
| `speeds_mph` | array (optional) | no | Up to 6 speeds in miles per hour, e.g. [60, 90, 110]. Optional if lap_time_s and track_length_miles are given. |
| `speed_labels` | array (optional) | no | Optional names for the speeds, same order and count, e.g. ['mid-corner', 'end of straight']. |
| `rev_limit_rpm` | number (optional) | no | Optional engine rev limit in RPM, e.g. 7500. Adds speed at the limit and over-limit flags. |
| `lap_time_s` | number (optional) | no | Optional lap time in seconds, e.g. 15.5. Give with track_length_miles; adds an 'average lap speed' column. |
| `track_length_miles` | number (optional) | no | Track length in miles, e.g. 0.375 for 3/8 mile. Give with lap_time_s. |

Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).
