# ModDog Connector for Hermes Agent

> **Beta Access Only:** ModDog is currently in beta. This connector is only for ModDog Beta access customers with an API key.

Connect **Hermes Agent** to ModDog's hosted read-only MCP server (`https://app.moddogbot.com/mcp`) and install the `moddog` skill for daily moderation digests, health briefs, rules audits, and community recaps.

Once configured and restarted, Hermes automatically discovers all granted tools under the `mcp_moddog_*` prefix.

## What's Included

- [`plugin.yaml`](plugin.yaml) — Hermes plugin metadata (`name: moddog`, `requires_env: [MODDOG_API_KEY]`).
- [`pyproject.toml`](pyproject.toml) — Package metadata (zero extra Python dependencies).
- [`config.example.yaml`](config.example.yaml) — Native Hermes `mcp_servers` configuration snippet.
- [`skills/moddog/SKILL.md`](skills/moddog/SKILL.md) — Hermes skill covering all 17 `mcp_moddog_*` tools, daily digest workflows, and read-only/privacy boundaries.

## Prerequisites

Create a scoped read-only API key in the [ModDog Dashboard](https://app.moddogbot.com) under **Settings -> API & MCP** (choose from `moderation`, `rules`, `analytics`, and `community`), and copy it once.

## Setup by Platform

### 1. Set `MODDOG_API_KEY`

- **macOS Desktop / Terminal**:
  Add the key to your Hermes `.env` file (`~/.hermes/.env`) or shell environment:
  ```bash
  MODDOG_API_KEY=YOUR_MODDOG_API_KEY
  ```
- **Linux / N5A (systemd or Docker)**:
  Add `MODDOG_API_KEY=YOUR_MODDOG_API_KEY` to your Hermes service `.env` file (for example, `~/.hermes/.env` or your container's env file) with `chmod 600`.
- **Windows**:
  Add `MODDOG_API_KEY=YOUR_MODDOG_API_KEY` to `%USERPROFILE%\.hermes\.env` or set a user environment variable in PowerShell:
  ```powershell
  [Environment]::SetEnvironmentVariable("MODDOG_API_KEY", "YOUR_MODDOG_API_KEY", "User")
  ```

Never commit your `.env` file or hardcode a real key in a shared repository.

### 2. Add ModDog to Hermes `config.yaml`

Merge the `mcp_servers` entry from [`config.example.yaml`](config.example.yaml) into your Hermes `config.yaml` (`~/.hermes/config.yaml` on macOS/Linux or `%USERPROFILE%\.hermes\config.yaml` on Windows):

```yaml
mcp_servers:
  moddog:
    url: "https://app.moddogbot.com/mcp"
    headers:
      Authorization: "Bearer ${MODDOG_API_KEY}"
    timeout: 60
    connect_timeout: 30
```

### 3. Install the `moddog` Skill

Copy the skill folder into Hermes's skills directory:

- **macOS / Linux (N5A)**:
  ```bash
  mkdir -p ~/.hermes/skills
  cp -R /path/to/moddog/connectors/hermes/skills/moddog ~/.hermes/skills/moddog
  ```
- **Windows (PowerShell)**:
  ```powershell
  New-Item -ItemType Directory -Force "$env:USERPROFILE\.hermes\skills" | Out-Null
  Copy-Item -Recurse -Force "C:\path\to\moddog\connectors\hermes\skills\moddog" "$env:USERPROFILE\.hermes\skills\moddog"
  ```

### 4. Restart Hermes to Auto-Discover Tools

Restart your Hermes Agent process (or Hermes Desktop app / systemd service on Linux/N5A) so it connects to `https://app.moddogbot.com/mcp` and registers the `mcp_moddog_*` tools allowed by your API key scopes.

## Verify the Connection

Ask Hermes:

> "Run `mcp_moddog_get_server_info` and show me the connected Discord server, granted scopes, and remaining rate limit."

## Example Prompts & Scheduled Digests

- **Morning moderation brief**: "Check ModDog enforcement status, pending flags, and moderation stats, and send me a short morning summary."
- **Weekly community report**: "Use ModDog to summarize our 7-day community analytics, active polls, upcoming events, and tracked campaign lift."
- **Bot & rules check**: "Audit our ModDog rules and bot security audit and list anything that needs admin review."

## Links

- Documentation: https://moddogbot.com/api-mcp.html
- Privacy Policy: https://moddogbot.com/privacy.html
