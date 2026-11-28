"""Call the DST public MCP server with the official Python client.

    python examples/python_client.py                      # public endpoint (not live yet)
    python examples/python_client.py --url http://127.0.0.1:8765/mcp

Needs `mcp` (pip install mcp==2.3.0). Lists the tools, then calls the calculators (and list_rule_classes)
and prints the structured results. Exits 1 if a call returns a tool error.
"""

from __future__ import annotations

import argparse
import json
import sys

import anyio
from mcp import Client

DEFAULT_URL = "https://mcp.dirtslingintech.com/mcp"


def show(title: str, data: object) -> None:
    print(f"\n== {title}")
    print(json.dumps(data, indent=2))


async def run(url: str) -> int:
    async with Client(url) as client:
        tools = (await client.list_tools()).tools
        print(f"{len(tools)} tools at {url}")
        for tool in tools:
            print(f"  - {tool.name}: {tool.title}")

        # 1. A calculator. Units are explicit: corner weights in pounds.
        scales = await client.call_tool(
            "calculate_cross_weight", {"lf": 560, "rf": 640, "lr": 480, "rr": 520, "unit": "lb"}
        )
        if scales.is_error:
            print("tool error:", scales.content[0].text, file=sys.stderr)
            return 1
        data = scales.structured_content
        show("calculate_cross_weight", {k: data[k] for k in ("status", "unit", "total_weight", "cross_weight_percent")})
        print("kind:", [p["kind"] for p in data["provenance"]], "| attribution:", data["attribution"])

        # 2. A second calculator: RPM at a given speed (tire rollout in inches).
        rpm = await client.call_tool(
            "calculate_gear_speed_rpm",
            {"solve_for": "rpm", "speed_mph": 90, "gear_ratio": 4.86, "tire_circumference_in": 88},
        )
        if rpm.is_error or rpm.structured_content["status"] != "ok":  # a non-ok status is not an answer
            print("no answer:", rpm.structured_content or rpm.content[0].text, file=sys.stderr)
            return 1
        show("calculate_gear_speed_rpm", rpm.structured_content)

        # 3. Which classes the server holds data for (only if that tool is enabled).
        if any(t.name == "list_rule_classes" for t in tools):
            classes = await client.call_tool("list_rule_classes", {})
            if not classes.is_error:
                show("list_rule_classes", classes.structured_content)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--url", default=DEFAULT_URL, help=f"MCP endpoint (default {DEFAULT_URL})")
    args = parser.parse_args()
    return anyio.run(run, args.url)


if __name__ == "__main__":
    sys.exit(main())
