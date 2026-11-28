// Call the DST public MCP server with the official TypeScript client (v2).
//   npm install @modelcontextprotocol/client@2.4.0
//   node typescript_client.mjs [url]      (default: https://mcp.dirtslingintech.com/mcp)
// Uses only calculator tools. Requires Node 20+.
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";

const url = process.argv[2] ?? "https://mcp.dirtslingintech.com/mcp";
const client = new Client({ name: "dst-example", version: "0.1.0" });
await client.connect(new StreamableHTTPClientTransport(new URL(url)));

const { tools } = await client.listTools();
console.log(`${tools.length} tools:`, tools.map((t) => t.name).join(", "));

const result = await client.callTool({
  name: "calculate_gear_ratio",
  arguments: { ring_and_pinion: 4.86, transmission_ratio: 1.0 },
});
if (result.isError) {
  console.error("tool error:", JSON.stringify(result.content));
  process.exit(1);
}
const data = result.structuredContent;
if (data.status !== "ok") {
  console.error("no answer:", data.status, data.missing_information);
  process.exit(1);
}
console.log("final_drive_ratio:", data.final_drive_ratio, "| attribution:", data.attribution);
await client.close();
