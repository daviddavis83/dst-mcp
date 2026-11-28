#!/usr/bin/env python3
"""Generate docs/tools.md from docs/tools.json (a captured MCP tools/list result).

    python scripts/gen_tools_reference.py            # rewrites docs/tools.md
    python scripts/gen_tools_reference.py --check    # exit 1 if docs/tools.md is stale

To refresh docs/tools.json from a running server (maintainers only):
    python -c "import json,anyio; from mcp import Client; ..."  # or the MCP Inspector:
    npx @modelcontextprotocol/inspector --cli https://mcp.dirtslingintech.com/mcp \
        --transport http --method tools/list --format json > docs/tools.json
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def type_of(spec: dict) -> str:
    if "anyOf" in spec:
        kinds = [type_of(s) for s in spec["anyOf"] if s.get("type") != "null"]
        return " or ".join(kinds) + " (optional)"
    t = spec.get("type", "any")
    if "enum" in spec:
        return "one of " + ", ".join(f"`{v}`" for v in spec["enum"])
    return t


def render(tools: list) -> str:
    out = [
        "# Tool reference",
        "",
        "Generated from `docs/tools.json` (a `tools/list` result captured 2026-11-28 from a local copy of the server, version 0.2.0, launch configuration: the two rules tools are switched off and not listed).",
        "Do not edit by hand: run `python scripts/gen_tools_reference.py`. The live server's `tools/list` is authoritative.",
        "",
        f"{len(tools)} tools. All are read-only, idempotent and closed-world.",
        "",
    ]
    for t in tools:
        ann = t.get("annotations", {})
        out += [
            f"## {t['name']}",
            "",
            f"**{t.get('title', t['name'])}**",
            "",
            t["description"],
            "",
            "Annotations: " + ", ".join(f"`{k}={str(v).lower()}`" for k, v in ann.items()),
            "",
            "| argument | type | required | description |",
            "|---|---|---|---|",
        ]
        schema = t["inputSchema"]
        req = set(schema.get("required", []))
        props = schema.get("properties", {})
        for name, spec in props.items():
            desc = spec.get("description", "").replace("|", "\\|")
            bounds = []
            for k in ("minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum", "maxLength"):
                if k in spec:
                    bounds.append(f"{k}={spec[k]}")
            if bounds:
                desc += f" ({', '.join(bounds)})"
            out.append(f"| `{name}` | {type_of(spec)} | {'yes' if name in req else 'no'} | {desc} |")
        if not props:
            out.append("| (none) | | | |")
        out.append("")
        out.append("Result: structured JSON with `status`, `provenance[]`, `assumptions[]`, `limitations[]`, `missing_information[]`, `attribution`, plus the fields in the tool's `outputSchema` (see `docs/tools.json`).")
        out.append("")
    return "\n".join(out)


def main() -> int:
    tools = json.loads((ROOT / "docs" / "tools.json").read_text(encoding="utf-8"))
    text = render(tools)
    target = ROOT / "docs" / "tools.md"
    if "--check" in sys.argv:
        ok = target.exists() and target.read_text(encoding="utf-8") == text
        print("OK" if ok else "STALE: run scripts/gen_tools_reference.py")
        return 0 if ok else 1
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(tools)} tools)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
