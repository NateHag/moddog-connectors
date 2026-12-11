# ModDog Extension for Gemini CLI

> **Beta Access Only:** ModDog is currently in beta. This extension is only for ModDog Beta access customers with an API key.

Connect **Gemini CLI** to your Discord server's read-only ModDog MCP server (`https://app.moddogbot.com/mcp`) to inspect pending flags, audit logs, rules, analytics, and community activity directly from your terminal.

## Prerequisites

1. **Gemini CLI** installed and working (`gemini --version`).
2. A **ModDog API key** created for your Discord server:
   - Open the [ModDog Dashboard](https://app.moddogbot.com) and select your server.
   - Go to **Settings -> API & MCP**.
   - Click **Create API Key**, pick the read-only scopes you want (`moderation`, `rules`, `analytics`, `community`), and copy the key once.

## Install

### From a local checkout of this repository

```bash
gemini extensions install /path/to/moddog/connectors/gemini
```

### From GitHub (once published)

```bash
gemini extensions install https://github.com/NateHag/moddog-connectors --path gemini
```

## Configure `MODDOG_API_KEY`

Export your ModDog API key in your shell before running `gemini`:

```bash
export MODDOG_API_KEY="YOUR_MODDOG_API_KEY"
```

To persist it across terminal sessions, add the export line to your `~/.zshrc` or `~/.bashrc` (keep your shell profile private and never commit API keys to git).

## Verify the Connection

Start `gemini` and run:

> "Call ModDog `get_server_info` and tell me which Discord server and scopes are connected."

You should see your server name, plan, granted scopes, and remaining rate limit.

## Example Prompts

- "Summarize any pending ModDog flags and tell me whether enforcement mode is active or shadow."
- "Search our ModDog audit log for spam actions and summarize the main reasons."
- "Pull 30-day community analytics and moderation stats from ModDog and highlight any recommendations."
- "Review our active rules, channel exemptions, and bot security audit for risky permissions."
- "List upcoming Discord events and summarize vote totals from our latest polls."

## Files in This Extension

- [`gemini-extension.json`](gemini-extension.json) — Gemini CLI extension manifest pointing to `https://app.moddogbot.com/mcp` with alias `moddog`.
- [`GEMINI.md`](GEMINI.md) — Operational instructions for Gemini covering scope checks, read-only rules, identity-free audit logs, and pagination.

## Links

- Documentation: https://moddogbot.com/api-mcp.html
- Privacy Policy: https://moddogbot.com/privacy.html
