#!/usr/bin/env python3
"""Fail if this public integration repo contains anything it must not publish.

    python scripts/check_forbidden.py [repo_root]      # default: parent of scripts/

Forbidden: server source, rules data, content files, secrets, private-repo references,
build junk. Also fails if required files are missing. Exit 0 = clean, 1 = violations.
Run it before every commit and in CI.
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
SELF = Path(__file__).resolve()

# Path components (directory or file names) that must never appear.
FORBIDDEN_DIRS = {"dst_mcp", "content", "tests", "loadtest", "deploy", "benchmark", "runs",
                  ".venv", "venv", "node_modules", "__pycache__", ".git", ".claude", "static", "media"}
# File name patterns.
FORBIDDEN_NAMES = [
    r"^rules_data.*", r"^rules_usra_.*", r".*\.pdf$", r".*\.(png|jpe?g|gif|svg|ico|webp)$", r".*\.pem$", r".*\.key$", r"^\.env.*", r".*\.sqlite3?$", r".*\.db$",
    r"^Dockerfile.*", r"^compose\.ya?ml$", r"^requirements.*\.txt$", r".*\.pyc$", r"^\.DS_Store$",
    r"^(CLAUDE|AGENTS)\.md$", r"^pytest\.ini$", r"^CONTRACT\.md$",
]
# Text patterns that must not appear in any text file (this script excluded).
FORBIDDEN_TEXT = [
    (r"\bfrom\s+dst_mcp\b|\bimport\s+dst_mcp\b|\bdst_mcp\.", "imports server source"),
    (r"rules_data|rules_usra_", "mentions a rules data file"),
    (r"(?i)\bdst_mcp\b", "mentions the server package"),
    (r"(?i)benchmark[ _-]?gold|gold[ _-]?(answers?|set)", "mentions benchmark gold"),
    (r"\bghp_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{30,}|\bxox[abp]-[A-Za-z0-9-]{10,}", "token-looking string"),
    (r"(?i)authorization\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._-]{16,}", "bearer token"),
    (r"gitlab\.com|racing_app", "mentions the private repository"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"\bsk-[A-Za-z0-9]{20,}", "API-key-looking string"),
    (r"\bAKIA[0-9A-Z]{16}\b", "AWS key id"),
    (r"(?i)\b(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]", "credential assignment"),
    (r"/Users/[A-Za-z0-9._-]+/", "local absolute path"),
]
REQUIRED = ["README.md", "SECURITY.md", "CHANGELOG.md", "LICENSE", "NOTICE", "server.json",
            "docs/tools.json", "docs/tools.md", "examples/python_client.py",
            "examples/typescript_client.mjs", "examples/curl_jsonrpc.sh", ".github/workflows/check.yml",
            "skill/dst-racing-tools/SKILL.md", "scripts/check_forbidden.py"]
MAX_FILE_BYTES = 2_000_000
# Files allowed to be long verbatim text (the license text itself).
VERBATIM_EXEMPT = {"LICENSE"}
# A single line this long, or this many consecutive long prose lines, looks like pasted
# rulebook text. Tool reference and JSON schemas are exempt (generated, no rule text).
LONG_LINE = 600
PROSE_RUN = 8
PROSE_EXEMPT = {"docs/tools.json", "docs/tools.md", "NOTICE"}


def verbatim_suspects(rel: str, text: str) -> list[str]:
    if rel in VERBATIM_EXEMPT or rel in PROSE_EXEMPT:
        return []
    out, run, start = [], 0, 0
    for i, line in enumerate(text.splitlines(), 1):
        if len(line) > LONG_LINE:
            out.append(f"{rel}:{i}: line over {LONG_LINE} chars (pasted passage?)")
        prose = len(line) > 70 and not line.lstrip().startswith(("|", "#", "-", "*", "{", "[", "\"", "`", "    "))
        if prose:
            if run == 0:
                start = i
            run += 1
            if run == PROSE_RUN:
                out.append(f"{rel}:{start}: {PROSE_RUN}+ consecutive long prose lines (verbatim rulebook passage?)")
        else:
            run = 0
    return out


def main() -> int:
    problems = []
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            problems.append(f"missing required file: {rel}")
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        parts = rel.parts
        if parts[0] == ".git":
            continue  # the published repo's own git metadata, not content
        if path.is_dir():
            if parts[-1] in FORBIDDEN_DIRS:
                problems.append(f"forbidden directory: {rel}/")
            continue
        if any(p in FORBIDDEN_DIRS for p in parts[:-1]):
            continue  # already reported at the directory
        for pat in FORBIDDEN_NAMES:
            if re.match(pat, path.name):
                problems.append(f"forbidden file name: {rel}")
        if path.resolve() == SELF or path.stat().st_size > MAX_FILE_BYTES:
            if path.stat().st_size > MAX_FILE_BYTES:
                problems.append(f"file larger than 2 MB: {rel}")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            problems.append(f"binary or unreadable file (review by hand): {rel}")
            continue
        problems.extend(verbatim_suspects(rel.as_posix(), text))
        for pat, why in FORBIDDEN_TEXT:
            m = re.search(pat, text)
            if m:
                line = text.count("\n", 0, m.start()) + 1
                problems.append(f"{rel}:{line}: {why}")
    for p in problems:
        print("FAIL:", p)
    if problems:
        print(f"{len(problems)} problem(s). Do not publish.")
        return 1
    print("OK: no forbidden paths or patterns; all required files present.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
