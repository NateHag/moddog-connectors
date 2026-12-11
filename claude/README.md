# ModDog Connector for Claude

Connect **ModDog** to Claude.ai, Claude Desktop, or Claude Code to inspect your Discord server's moderation queue, identity-free audit log, rules, analytics, and community activity in plain English.

All 17 ModDog MCP tools are **read-only**. Claude cannot edit rules, delete messages, ban members, or change settings in your server.

## Option 1: Claude.ai and Claude Desktop (OAuth 2.1)

Claude supports ModDog's hosted OAuth 2.1 remote MCP server with no manual API key required:

1. In **Claude.ai** or **Claude Desktop**, open **Settings -> Connectors** (or **Integrations**).
2. Click **Add custom connector**.
3. Enter:
   - **Name**: `ModDog`
   - **Remote MCP server URL**: `https://app.moddogbot.com/mcp`
4. Click **Connect**.
5. Sign in with Discord on the ModDog authorization screen, choose the Discord server you administer, and select which read-only scopes to grant (`moderation`, `rules`, `analytics`, `community`).
6. Approve the connection. Claude will load only the tools allowed by the scopes you chose.

To disconnect later, revoke the grant in Claude's connector settings or under **Settings -> API & MCP** in the ModDog Dashboard.

## Option 2: Claude Code CLI

### Using OAuth 2.1 (recommended)

```bash
claude mcp add --transport http moddog https://app.moddogbot.com/mcp
```

Run `/mcp` inside Claude Code and follow the browser sign-in prompt to pick your server and scopes.

### Using a ModDog API Key

If you prefer a per-server Bearer API key (for example, in headless shells or CI):

1. Create a scoped key in the ModDog Dashboard under **Settings -> API & MCP**.
2. Export the key in your shell:
   ```bash
   export MODDOG_API_KEY="YOUR_MODDOG_API_KEY"
   ```
3. Register the MCP server:
   ```bash
   claude mcp add --transport http moddog https://app.moddogbot.com/mcp \
     --header "Authorization: Bearer ${MODDOG_API_KEY}"
   ```

## Available Scopes

| Scope | What Claude Can Read |
| :--- | :--- |
| *(always included)* | Connected server name, plan, granted scopes, and remaining rate limit (`get_server_info`). |
| `moderation` | Pending flag queue, identity-free audit log, enforcement mode, and member strike standings. |
| `rules` | Imported/custom rules, detection categories, sensitivity levels, exemptions, and setup checklist. |
| `analytics` | Moderation counts, monthly quota usage, community health trends, campaigns, and recommendations. |
| `community` | Events, polls, image contests, giveaways (public summaries only), Auto FAQ, and bot security audits. |

## Example Prompts

- "Check ModDog for any pending flags in the queue and summarize why they were flagged."
- "Compare our moderation volume and community health trends over the last 30 days."
- "Review our active server rules and channel exemptions, then check if the bot security audit found any risky permissions."
- "Summarize the results of our recent polls and list upcoming Discord events."

## Directory Submission Kit

For Anthropic Official Connectors Directory metadata, OAuth endpoints, complete tool catalog, and reviewer test steps, see [SUBMISSION.md](SUBMISSION.md).

## Links

- Documentation: https://moddogbot.com/api-mcp.html
- Privacy Policy: https://moddogbot.com/privacy.html
