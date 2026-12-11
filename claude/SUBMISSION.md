# ModDog — Anthropic Official Connectors Directory Submission Kit

This document contains the complete submission metadata, OAuth 2.1 configuration, read-only tool catalog, example prompts, and reviewer test checklist for listing **ModDog** in the Anthropic Official Connectors Directory.

---

## 1. Directory Listing Metadata

- **Connector Name**: `ModDog`
- **Category**: Community Management / Moderation / Analytics
- **Short Description** *(under 120 chars)*:
  > Read-only access to your Discord server's ModDog moderation queue, rules, analytics, and community activity.
- **Long Description**:
  > ModDog helps Discord server admins and moderators inspect what is happening in their community without leaving Claude. Connect a Discord server you manage to review pending moderation flags, search identity-free audit logs, check enforcement mode and raid protection status, audit server rules and bot permissions, review 30-day community health trends, and summarize polls, contests, giveaways, events, and Auto FAQ entries.
  >
  > Every tool exposed by ModDog's MCP server is strictly read-only (`readOnlyHint: true`, `destructiveHint: false`). Access is scoped per Discord server across four optional scopes (`moderation`, `rules`, `analytics`, `community`) so admins grant only the sections they want Claude to read. ModDog audit logs are identity-free, and giveaway tools omit sponsor contact details and private entrant lists.
- **Remote MCP Server URL**: `https://app.moddogbot.com/mcp`
- **Transport**: Streamable HTTP (JSON-RPC 2.0)
- **Supported MCP Protocol Versions**: `2025-06-18`, `2025-03-26`, `2024-11-05`
- **Website**: `https://moddogbot.com`
- **Documentation & Support**: `https://moddogbot.com/api-mcp.html`
- **Privacy Policy**: `https://moddogbot.com/privacy.html`

---

## 2. OAuth 2.1 Discovery & Endpoints

ModDog implements OAuth 2.1 with PKCE and Dynamic Client Registration (RFC 7591) plus Protected Resource Metadata (RFC 9728) and Authorization Server Metadata (RFC 8414).

| Purpose | URL |
| :--- | :--- |
| Protected Resource Metadata | `https://app.moddogbot.com/.well-known/oauth-protected-resource` |
| Authorization Server Metadata | `https://app.moddogbot.com/.well-known/oauth-authorization-server` |
| Dynamic Client Registration | `https://app.moddogbot.com/oauth/register` |
| Authorization Endpoint | `https://app.moddogbot.com/oauth/authorize` |
| Token Endpoint | `https://app.moddogbot.com/oauth/token` |
| Token Revocation Endpoint | `https://app.moddogbot.com/oauth/revoke` |

### Supported Scopes

| Scope | Description |
| :--- | :--- |
| `moderation` | Pending flag queue, identity-free audit log, enforcement mode, and strike standings. |
| `rules` | Server rules, category sensitivity, channel exemptions, and setup status. |
| `analytics` | Moderation stats, community health trends, campaigns, and recommendations. |
| `community` | Events, polls, contests, giveaways (no sponsor contacts), Auto FAQ, and bot audits. |

- Scope filtering is enforced server-side: `tools/list` returns only tools matching the token's granted scopes (plus `get_server_info`), and `tools/call` rejects any tool outside the granted scopes.
- Per-key / per-grant rate limit: **60 requests/minute** and **1,000 requests/hour**.

---

## 3. Complete Read-Only Tool Catalog (17 Tools)

Every tool sets the following MCP tool annotations:

```json
{
  "readOnlyHint": true,
  "destructiveHint": false,
  "idempotentHint": true,
  "openWorldHint": false
}
```

### Always Available (No Scope Required)

| Tool Name | Annotations | Parameters | Description |
| :--- | :--- | :--- | :--- |
| `get_server_info` | `readOnlyHint: true` | *(none)* | Get the connected Discord server's name, plan, API key scopes, and remaining rate limit. |

### `moderation` Scope (4 Tools)

| Tool Name | Annotations | Parameters | Description |
| :--- | :--- | :--- | :--- |
| `list_flags` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0) | List pending moderation flags waiting in the server's flag queue. |
| `list_audit_log` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0), `category`, `q` | List recent identity-free moderation actions and decisions from the server audit log. |
| `get_enforcement_status` | `readOnlyHint: true` | *(none)* | Get the server's current enforcement mode (active/shadow), halt status, and raid/nuke protection settings. |
| `list_member_strikes` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0), `q`, `only_with_strikes` (bool) | List server members and their active conduct points or strikes. |

### `rules` Scope (2 Tools)

| Tool Name | Annotations | Parameters | Description |
| :--- | :--- | :--- | :--- |
| `list_rules` | `readOnlyHint: true` | *(none)* | Get the server's imported/custom rules, detection categories, sensitivity levels, policies, and exemptions. |
| `get_server_status` | `readOnlyHint: true` | *(none)* | Get ModDog's setup checklist, monitored channels, and any degraded health conditions. |

### `analytics` Scope (4 Tools)

| Tool Name | Annotations | Parameters | Description |
| :--- | :--- | :--- | :--- |
| `get_moderation_stats` | `readOnlyHint: true` | *(none)* | Get moderation counts (flagged, actioned, awaiting), impact totals, and monthly message quota usage. |
| `get_community_analytics` | `readOnlyHint: true` | `range_days` (1-365, default 30) | Get community health analytics, activity trends, cohorts, and AI weekly summary (if enabled). |
| `list_campaigns` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0) | List tracked community campaigns, suggestions, and measured engagement lift. |
| `list_recommendations` | `readOnlyHint: true` | *(none)* | Get rule-based moderation and community recommendations for the server. |

### `community` Scope (6 Tools)

| Tool Name | Annotations | Parameters | Description |
| :--- | :--- | :--- | :--- |
| `list_events` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0), `status` (`all` \| `upcoming` \| `past`) | List upcoming and past Discord events tracked by ModDog. |
| `list_polls` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0) | List active and closed ModDog polls along with vote totals and sentiment summaries. |
| `list_contests` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0), `contest_id` | List ranked image contests, or inspect one contest's entries and voting tally by `contest_id`. |
| `list_giveaways` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0), `giveaway_id` | List server giveaways and status (sponsor contact details and private entrant lists are omitted). |
| `list_faq` | `readOnlyHint: true` | `limit` (1-100), `offset` (>=0) | List Auto FAQ answers, known issues, and open bug reports for the server. |
| `get_bot_audit` | `readOnlyHint: true` | *(none)* | Get the server's bot security audit, permission risks, and safety scores. |

---

## 4. Example Prompts for Directory Listing

1. **Moderation Queue Briefing** (`moderation`)
   > "Show me the pending flags in ModDog, group them by category, and check whether our enforcement mode is currently active or in shadow mode."
2. **Weekly Community Health Review** (`analytics`)
   > "Pull our 30-day community analytics, moderation counts, and top recommendations from ModDog and draft a short summary for our moderator team."
3. **Rules and Bot Security Audit** (`rules`, `community`)
   > "List our current ModDog rules and channel exemptions, then check our bot security audit for any third-party bots with risky permissions."
4. **Community Events and Polls Recap** (`community`)
   > "What upcoming Discord events do we have scheduled, and what were the vote totals on our most recent ModDog polls?"
5. **Campaign Impact Check** (`analytics`)
   > "Check our tracked ModDog campaigns and summarize which ones showed measurable engagement lift."

---

## 5. Privacy & Data Boundaries

- **Read-only by design**: No tool mutates Discord state, ModDog settings, or member records.
- **Per-server isolation**: Every OAuth grant and API key is bound to a single Discord server (`guild_hash`). Cross-server queries are impossible.
- **Identity-free audit logs**: `list_audit_log` returns action, category, and reason summaries without exposing raw member usernames or personal identifiers.
- **Redacted giveaway data**: `list_giveaways` omits sponsor contact details and private entrant lists.
- **No stored plaintext keys**: API keys are hashed with SHA-256 on creation; OAuth tokens can be revoked at `/oauth/revoke` or in the ModDog Dashboard.

---

## 6. Reviewer Test Checklist

Use this checklist when validating the connector for Anthropic directory approval:

- [ ] **OAuth 2.1 Discovery**: Verify `GET /.well-known/oauth-protected-resource` returns the authorization server URL and `GET /.well-known/oauth-authorization-server` lists `/oauth/register`, `/oauth/authorize`, `/oauth/token`, and `/oauth/revoke` with `S256` PKCE support.
- [ ] **Consent & Server Selection**: Complete the OAuth flow with a test Discord account that administers a server with ModDog installed. Confirm the consent screen lets the admin choose one server and toggle individual scopes.
- [ ] **Tool Annotations**: Call `tools/list` and verify every returned tool includes `"readOnlyHint": true`, `"destructiveHint": false`, `"idempotentHint": true`, and `"openWorldHint": false`.
- [ ] **Scope Enforcement**: Connect with only `analytics` granted. Confirm `tools/list` returns `get_server_info` plus the 4 `analytics` tools only, and calling `list_flags` returns `isError: true` with a permission-denied message.
- [ ] **Full Catalog Smoke Test**: Connect with all 4 scopes (`moderation`, `rules`, `analytics`, `community`) and verify `tools/list` returns all 17 tools and each executes without unexpected errors.
- [ ] **Pagination & Validation**: Call `list_audit_log` with `limit: 5, offset: 0` and confirm bounded results; pass an invalid argument (e.g., `range_days: 999` on `get_community_analytics`) and verify a clear `isError: true` response.
- [ ] **Privacy Check**: Confirm `list_audit_log` contains no member PII and `list_giveaways` omits sponsor contact info and private entrant lists.
- [ ] **Token Revocation**: Revoke the token via `/oauth/revoke` (or the ModDog Dashboard) and verify subsequent `POST /mcp` calls return `401 Unauthorized`.
