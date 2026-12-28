import type { Mcp } from "@opencode/plugin";

export const mcpServers: Record<string, Mcp.ServerConfig> = {
  context7: { type: "remote", url: "https://mcp.context7.com/mcp/oauth" },
  exa: { type: "remote", url: "https://mcp.exa.ai/mcp?login" },
  github: {
    type: "remote",
    url: "https://api.githubcopilot.com/mcp/",
    oauth: false,
    headers: {
      Authorization: `Bearer ${process.env.GITHUB_PERSONAL_ACCESS_TOKEN ?? ""}`,
      "X-MCP-Features": "mcp_apps_disable_form_deferral",
    },
  },
  icloud: { type: "local", command: ["icloud-headless-mcp", "serve", "--access", "write"] },
};
