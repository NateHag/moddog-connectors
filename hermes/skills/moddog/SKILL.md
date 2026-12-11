---
name: moddog
description: "Read-only access to a Discord server's ModDog moderation queue, identity-free audit log, rules, analytics, campaigns, and community activity via Hermes MCP."
version: "1.0.0"
platforms:
  - linux
  - macos
  - windows
metadata:
  hermes:
    tags:
      - discord
      - moderation
      - moddog
      - mcp
      - community
---

# ModDog Skill for Hermes Agent

This skill teaches Hermes Agent how to query a connected Discord server through ModDog's hosted MCP server (`https://app.moddogbot.com/mcp`). Hermes automatically prefixes discovered tools from the `moddog` server as `mcp_moddog_<tool_name>`.

## Read-Only Guarantees

Every `mcp_moddog_*` tool is strictly **read-only** (`readOnlyHint: true`, `destructiveHint: false`). Hermes cannot edit rules, approve or dismiss flags, delete Discord messages, issue member strikes, or alter bot settings. When an operator asks to take an action, summarize the findings clearly and direct them to the ModDog Dashboard (`https://app.moddogbot.com`) or Discord.

## Scope Discovery First

When starting a new check or whenever you are unsure which server or scopes are active, call `mcp_moddog_get_server_info` first. It requires no scope and returns the server name, plan, granted scopes (`moderation`, `rules`, `analytics`, `community`), and remaining rate limit (60 requests/minute, 1,000 requests/hour).

Only call tools inside the granted scopes. If a tool returns a permission-denied error, report which scope is missing rather than retrying.

## Tool Reference (`mcp_moddog_*`)

### Always Available
- `mcp_moddog_get_server_info` — Connected Discord server name, plan, API key scopes, and remaining rate limit.

### `moderation` Scope
- `mcp_moddog_list_flags` — Pending moderation flags waiting in the flag queue (`limit`, `offset`).
- `mcp_moddog_list_audit_log` — Recent identity-free moderation actions and decisions (`limit`, `offset`, `category`, `q`).
- `mcp_moddog_get_enforcement_status` — Active vs shadow enforcement mode, halt status, and raid/nuke protection settings.
- `mcp_moddog_list_member_strikes` — Server members and active conduct points/strikes (`limit`, `offset`, `q`, `only_with_strikes`).

### `rules` Scope
- `mcp_moddog_list_rules` — Imported/custom rules, detection categories, sensitivity levels, policies, and exemptions.
- `mcp_moddog_get_server_status` — Setup checklist, monitored channels, and any degraded health conditions.

### `analytics` Scope
- `mcp_moddog_get_moderation_stats` — Moderation counts (flagged, actioned, awaiting), impact totals, and monthly message quota usage.
- `mcp_moddog_get_community_analytics` — Community health analytics, activity trends, cohorts, and AI weekly summary (`range_days`: 1–365, default 30).
- `mcp_moddog_list_campaigns` — Tracked community campaigns, suggestions, and measured engagement lift (`limit`, `offset`).
- `mcp_moddog_list_recommendations` — Rule-based moderation and community recommendations.

### `community` Scope
- `mcp_moddog_list_events` — Upcoming and past Discord events (`limit`, `offset`, `status`: `all` | `upcoming` | `past`).
- `mcp_moddog_list_polls` — Active and closed polls with vote totals and sentiment summaries (`limit`, `offset`).
- `mcp_moddog_list_contests` — Ranked image contests or one contest's entries and vote tally (`limit`, `offset`, `contest_id`).
- `mcp_moddog_list_giveaways` — Public giveaway summaries without sponsor contacts or private entrant lists (`limit`, `offset`, `giveaway_id`).
- `mcp_moddog_list_faq` — Auto FAQ answers, known issues, and open bug reports (`limit`, `offset`).
- `mcp_moddog_get_bot_audit` — Bot security audit, permission risks, and safety scores.

## Recommended Workflows

### Daily Moderation & Health Digest
Ideal for a scheduled morning brief or on-demand check-in:
1. Call `mcp_moddog_get_server_info` to confirm the server and available scopes.
2. Call `mcp_moddog_get_enforcement_status` and `mcp_moddog_get_server_status` (if `rules` is granted) to surface any halted enforcement, shadow mode, or degraded health alerts at the top.
3. Call `mcp_moddog_get_moderation_stats` (`analytics`) for awaiting flag counts and monthly quota usage.
4. Call `mcp_moddog_list_flags` (`limit: 25`) to summarize any waiting flags grouped by category.
5. Call `mcp_moddog_list_audit_log` (`limit: 25`) to highlight notable recent enforcement actions without fabricating member identities.
6. Keep the digest concise: status banner first, then pending queue, then quota and recommendations (`mcp_moddog_list_recommendations`).

### Weekly Community & Campaign Brief
1. Call `mcp_moddog_get_community_analytics` (`range_days: 7` or `30`).
2. Call `mcp_moddog_list_campaigns`, `mcp_moddog_list_events` (`status: "upcoming"`), and `mcp_moddog_list_polls`.
3. Summarize real returned numbers only; never invent metrics or trends when data is sparse.

### Security & Rules Hygiene Check
1. Call `mcp_moddog_list_rules` and `mcp_moddog_get_bot_audit`.
2. Flag disabled categories, broad channel exemptions, or third-party bots with risky permissions.

## Privacy & Pagination Rules

- **Identity-free audit logs**: `mcp_moddog_list_audit_log` intentionally strips Discord member identities. Never guess usernames or user IDs from audit rows.
- **Giveaway redaction**: `mcp_moddog_list_giveaways` omits sponsor contacts and private entrant lists.
- **Pagination**: Use `limit` (default 25, max 100) and `offset` (>= 0), and use filter arguments (`category`, `q`, `status`, `contest_id`, `giveaway_id`, `range_days`) before fetching additional pages.
