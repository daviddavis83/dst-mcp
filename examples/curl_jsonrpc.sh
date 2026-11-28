#!/usr/bin/env bash
# Raw JSON-RPC over Streamable HTTP with curl. Needs curl and jq.
#   ./curl_jsonrpc.sh [url]      (default: https://mcp.dirtslingintech.com/mcp)
# The server is stateless: no session id is needed between calls.
set -euo pipefail
URL="${1:-https://mcp.dirtslingintech.com/mcp}"
post() {
  curl -sS -X POST "$URL" \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json, text/event-stream' \
    -d "$1"
}

echo "--- initialize"
post '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl","version":"1"}}}' \
  | jq '.result.serverInfo'

echo "--- tools/list"
post '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | jq -r '.result.tools[].name'

echo "--- tools/call calculate_cross_weight"
post '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"calculate_cross_weight","arguments":{"lf":560,"rf":640,"lr":480,"rr":520,"unit":"lb"}}}' \
  | jq '.result.structuredContent | {status, total_weight, cross_weight_percent}'
