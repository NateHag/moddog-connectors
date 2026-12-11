# ModDog Gemini CLI Guide

You are connected to **ModDog's read-only MCP server** (`moddog`) for one Discord server. Use these rules whenever the user asks about Discord moderation, rules, analytics, or community activity.

## 1. Check Server & Scopes First

- When you are unsure which Discord server is connected or which scopes are enabled on the user's API key, call `get_server_info` first. It requires no scope and returns the server name, plan, granted scopes (`moderation`, `rules`, `analytics`, `community`), and remaining rate limit.
- Only call tools within the granted scopes. If a tool returns a permission-denied error for a missing scope, do not retry it. Tell the user which scope is needed (`moderation`, `rules`, `analytics`, or `community`) so they can issue a key with that scope in the ModDog Dashboard.

## 2. Available Read-Only Tools

- **Always available**: `get_server_info`
- **`moderation`**: `list_flags`, `list_audit_log`, `get_enforcement_status`, `list_member_strikes`
- **`rules`**: `list_rules`, `get_server_status`
- **`analytics`**: `get_moderation_stats`, `get_community_analytics`, `list_campaigns`, `list_recommendations`
- **`community`**: `list_events`, `list_polls`, `list_contests`, `list_giveaways`, `list_faq`, `get_bot_audit`

All tools are strictly read-only. You cannot edit rules, dismiss flags, delete messages, or issue strikes through MCP. If the user asks to make a change, explain that the ModDog MCP connection is read-only and point them to the ModDog Dashboard (`https://app.moddogbot.com`) or Discord slash commands.

## 3. Privacy & Accuracy Rules

- **Identity-free audit logs**: `list_audit_log` intentionally omits raw member identities. Summarize counts, categories, actions, and reason summaries accurately. Never guess, fabricate, or infer Discord usernames or user IDs from audit entries.
- **Giveaway privacy**: `list_giveaways` omits sponsor contact details and private entrant lists. State clearly if a user asks for fields that ModDog does not expose.
- **No invented numbers**: Report only counts, quotas, and metrics actually returned by tool responses. If a list is empty, say there are no matching items.

## 4. Pagination & Filters

- List tools accept `limit` (default `25`, max `100`) and `offset` (default `0`). Start with a reasonable `limit` (such as `25`) and paginate with `offset` only when the user needs more records or when summarizing a larger set.
- Use built-in filters before fetching everything:
  - `list_audit_log`: filter with `category` (e.g., `spam`, `harassment`, `toxicity`) or `q` (text search).
  - `list_member_strikes`: `only_with_strikes` defaults to `true`; filter by name or role with `q`.
  - `get_community_analytics`: pass `range_days` (`1` to `365`, default `30`).
  - `list_events`: filter by `status` (`all`, `upcoming`, or `past`).
  - `list_contests` / `list_giveaways`: pass `contest_id` or `giveaway_id` for a single item's detail summary.
- Be mindful of rate limits (60 requests/minute, 1,000 requests/hour). Batch your questions logically instead of looping over many tiny pages unnecessarily.
