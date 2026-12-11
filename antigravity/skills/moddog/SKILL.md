---
name: moddog
description: "Read-only workflows for inspecting a Discord server's ModDog moderation queue, identity-free audit log, rules, analytics, campaigns, and community activity via the hosted ModDog MCP server."
---

# ModDog Skill

Use the `moddog` MCP server (`https://app.moddogbot.com/mcp`) to answer questions about a connected Discord server's moderation, rules, analytics, and community programs.

All 17 ModDog MCP tools are **read-only**. Never imply you can modify server rules, clear flags, delete messages, or issue member strikes through MCP. When an admin wants to change a setting or act on a flag, direct them to the ModDog Dashboard (`https://app.moddogbot.com`) or Discord slash commands.

## Always Start With Scope Awareness

If you have not checked the connected server yet in this conversation, call `get_server_info` first. It requires no scope and returns:

- Connected Discord server name and plan
- Granted scopes (`moderation`, `rules`, `analytics`, `community`)
- Remaining rate limit (60 requests/minute, 1,000 requests/hour)

Only call tools within the granted scopes. If a user asks for a section whose scope is missing, tell them which scope to add when creating or updating their ModDog key instead of retrying denied tools.

## Practical Workflows

### 1. Server Health Brief
Use when the user asks "how is my server doing?" or wants a daily/weekly check-in:
1. Call `get_server_info` to confirm the server and granted scopes.
2. Call `get_server_status` (`rules`) for setup checklist items, monitored channels, and any degraded health warnings.
3. Call `get_enforcement_status` (`moderation`) to report whether enforcement is `active` or `shadow`, whether moderation is halted, and whether raid/nuke protection is enabled.
4. Call `get_moderation_stats` (`analytics`) for flagged, actioned, awaiting counts, and monthly message quota usage.
5. Call `get_community_analytics` (`analytics`, default `range_days: 30`) for recent trends and any enabled weekly summary.
6. Present a short plain-English brief highlighting anything that needs admin attention first (degraded health, halted enforcement, backlog of awaiting flags, or approaching monthly quota).

### 2. Flag Queue Triage Summary
Use when a moderator wants to review pending flags or recent enforcement patterns (`moderation` scope):
1. Call `list_flags` (`limit: 25`, paginate with `offset` if needed) and group pending items by category and severity/reason.
2. Call `list_audit_log` (filter by `category` or `q` when investigating a specific issue) to compare pending flags against recent decisions.
3. Call `list_member_strikes` (`only_with_strikes: true`) if the moderator asks about repeat conduct points or active strikes.
4. Summarize patterns clearly and remind the moderator that actual approve/dismiss actions happen in the ModDog Dashboard or Discord flag cards.

### 3. Rules & Security Audit
Use when reviewing server policy hygiene (`rules`, `analytics`, `community` scopes):
1. Call `list_rules` to inspect imported/custom rules, detection categories, sensitivity levels, policies, and channel/role exemptions.
2. Call `get_server_status` to spot unmonitored channels or incomplete setup steps.
3. Call `get_bot_audit` (`community`) to surface third-party bots with risky permissions or low safety scores.
4. Call `list_recommendations` (`analytics`) to include ModDog's built-in rule and moderation recommendations.
5. Present concrete findings ordered by risk or operational impact.

### 4. Campaign Lift & Community Review
Use when checking engagement programs (`analytics` and `community` scopes):
1. Call `list_campaigns` (`analytics`) to review tracked campaigns, suggestions, and measured engagement lift.
2. Call `list_events` (`status: "upcoming"` or `"past"`), `list_polls`, `list_contests` (pass `contest_id` for detailed entries/votes), `list_giveaways` (pass `giveaway_id` for one public summary), and `list_faq` as relevant to the user's question.
3. Report only the metrics returned by ModDog; do not extrapolate engagement numbers that are not present in the response.

## Privacy Boundaries & Pagination

- **Identity-free audit logs**: `list_audit_log` deliberately omits raw Discord member identities. Summarize categories, actions, and reasons faithfully without guessing or inventing usernames or user IDs.
- **Redacted giveaway data**: `list_giveaways` excludes sponsor contact details and private entrant lists. Never fabricate missing fields.
- **Pagination**: List endpoints accept `limit` (1–100, default 25) and `offset` (>= 0). Fetch only as many pages as needed to answer the user's question accurately.
