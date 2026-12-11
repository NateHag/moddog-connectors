# ModDog Plugin for Antigravity

Install the official **ModDog** plugin in Antigravity Desktop to connect to ModDog's hosted read-only MCP server (`https://app.moddogbot.com/mcp`) and load ModDog's operational workflows skill.

## What's Included

- [`plugin.json`](plugin.json) — Antigravity plugin manifest (`moddog`).
- [`mcp_config.json`](mcp_config.json) — Remote MCP server configuration for `https://app.moddogbot.com/mcp`.
- [`skills/moddog/SKILL.md`](skills/moddog/SKILL.md) — Workflow instructions for server health briefs, flag triage summaries, rules and bot audits, campaign lift reviews, and privacy boundaries.

## Local Installation (Desktop GUI)

### 1. Copy the plugin folder

Copy this directory into your local Antigravity plugins folder:

```bash
mkdir -p ~/.gemini/config/plugins
cp -R /path/to/moddog/connectors/antigravity ~/.gemini/config/plugins/moddog
```

### 2. Configure authentication

You have two options:

- **Option A — Environment variable (recommended for API keys):**
  1. Create a scoped read-only API key in the [ModDog Dashboard](https://app.moddogbot.com) under **Settings -> API & MCP**.
  2. Export `MODDOG_API_KEY` in the shell or environment used to launch Antigravity Desktop:
     ```bash
     export MODDOG_API_KEY="YOUR_MODDOG_API_KEY"
     ```
  3. Keep `mcp_config.json` as-is (`"Authorization": "Bearer ${MODDOG_API_KEY}"`).
- **Option B — Direct key in your local plugin copy:**
  If Antigravity Desktop is launched from macOS Finder/Dock without shell exports, replace `${MODDOG_API_KEY}` in your local copy at `~/.gemini/config/plugins/moddog/mcp_config.json` with your personal key. Keep that file private (`chmod 600 ~/.gemini/config/plugins/moddog/mcp_config.json`) and never commit it to git.
- **Option C — OAuth 2.1 (when enabled in Plugins Manager):**
  If your Antigravity build supports OAuth 2.1 remote MCP sign-in in the Plugins Manager, remove the `headers` block from `~/.gemini/config/plugins/moddog/mcp_config.json` and sign in with Discord via ModDog's OAuth screen when prompted.

### 3. Enable in Antigravity Desktop

1. Open **Antigravity Desktop**.
2. Open **Customizations** (or **Plugins Manager**) from the sidebar.
3. Find **ModDog** in your installed plugins list and toggle it **On**.
4. Start a new chat (or continue on your next turn) and verify with:
   > "Use ModDog `get_server_info` to check which Discord server and scopes are connected."

The plugin loads live once enabled — you can disable or remove it from the same Customizations page at any time.

## Links

- API & MCP Reference: https://moddogbot.com/api-mcp.html
- Privacy Policy: https://moddogbot.com/privacy.html
