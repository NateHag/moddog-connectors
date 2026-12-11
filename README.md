# ModDog Official Connectors

Installable connector packages for connecting **ModDog** to Claude, Gemini CLI, Antigravity, and Hermes Agent.

Every connector talks to ModDog's hosted remote MCP server at:

```text
https://app.moddogbot.com/mcp
```

All 17 MCP tools are **read-only**. They expose your Discord server's moderation queue, identity-free audit log, rules, analytics, and community activity scoped strictly to one server and the scopes you approve. ModDog never allows an MCP client to edit rules, delete messages, ban members, or change server settings.

## Available Connectors

| Client | Package | Auth Method | Setup Guide |
| :--- | :--- | :--- | :--- |
| **Claude** (Claude.ai, Claude Desktop, Claude Code) | [`claude/`](claude/) | OAuth 2.1 (1-click) or Bearer API key | [claude/README.md](claude/README.md) |
| **Gemini CLI** | [`gemini/`](gemini/) | Bearer API key (`MODDOG_API_KEY`) | [gemini/README.md](gemini/README.md) |
| **Antigravity** | [`antigravity/`](antigravity/) | Bearer API key (`MODDOG_API_KEY`) or OAuth | [antigravity/README.md](antigravity/README.md) |
| **Hermes Agent** | [`hermes/`](hermes/) | Bearer API key (`MODDOG_API_KEY`) | [hermes/README.md](hermes/README.md) |

## Scopes

Access is controlled by four read-only scopes per Discord server. `get_server_info` is always available so the client can see which server and scopes are connected.

- **`moderation`**: Pending flag queue, identity-free audit log, enforcement mode, and member strike standings.
- **`rules`**: Imported and custom server rules, category sensitivity, channel exemptions, and setup health.
- **`analytics`**: Moderation counts, monthly quota usage, community health trends, tracked campaigns, and recommendations.
- **`community`**: Events, polls, image contests, giveaways (public summary only), Auto FAQ, and bot security audits.

Rate limits are **60 requests/minute** and **1,000 requests/hour** per API key or OAuth grant.

## Getting an API Key

For clients that use a Bearer API key (`MODDOG_API_KEY`):

1. Open the [ModDog Dashboard](https://app.moddogbot.com) and pick your Discord server.
2. Go to **Settings -> API & MCP**.
3. Create a new key, pick only the scopes you want, and choose an expiry (`30d`, `90d`, `1y`, or `never`).
4. Copy the key once (ModDog stores only a SHA-256 hash) and store it in your environment variable `MODDOG_API_KEY`.

Claude.ai and Claude Desktop can connect directly with OAuth 2.1 without creating a manual key.

## Publishing to a Public Connectors Repository

Once ModDog's API and MCP server are live in production, you can mirror `connectors/` into a standalone public GitHub repository (for example, `NateHag/moddog-connectors`) so users can install directly from GitHub:

1. Create the public GitHub repository `NateHag/moddog-connectors` with a clean `README.md` and license.
2. Copy or subtree-push the contents of `connectors/`:
   ```bash
   git subtree split --prefix=connectors -b connectors-release
   git push git@github.com:NateHag/moddog-connectors.git connectors-release:main
   ```
3. Verify each package installs cleanly from the public repo:
   - **Gemini CLI**: `gemini extensions install https://github.com/NateHag/moddog-connectors --path gemini` (or mirror `gemini/` as its own extension repo if needed).
   - **Claude**: Submit using [`claude/SUBMISSION.md`](claude/SUBMISSION.md) against `https://app.moddogbot.com/mcp`.
   - **Antigravity**: Users copy `antigravity/` into `~/.gemini/config/plugins/moddog/` and enable it in Antigravity Desktop.
   - **Hermes Agent**: Users copy `hermes/skills/moddog/` into their Hermes skills folder and merge `hermes/config.example.yaml` into their Hermes config.
4. Keep `connectors/` in the main ModDog repository as the source of truth and re-run `pytest -n 0 tests/test_connectors_manifests.py` before every release sync.

## Documentation & Support

- API & MCP Reference: https://moddogbot.com/api-mcp.html
- Privacy Policy: https://moddogbot.com/privacy.html
