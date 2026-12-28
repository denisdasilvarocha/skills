import type { Mcp } from "@opencode/plugin";

export const mcpServers: Record<string, Mcp.ServerConfig> = {
  context7: { type: "remote", url: "https://mcp.context7.com/mcp/oauth" },
  exa: { type: "remote", url: "https://mcp.exa.ai/mcp?login" },
  icloud: { type: "local", command: ["icloud-headless-mcp", "serve", "--access", "write"] },
};
