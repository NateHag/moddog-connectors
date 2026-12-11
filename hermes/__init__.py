"""Official ModDog read-only plugin for Hermes Agent.

Registers ModDog's 17 read-only REST API tools under the ``moddog`` toolset
using pure Python stdlib (zero external dependencies).
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

DEFAULT_BASE_URL = "https://app.moddogbot.com"
DEFAULT_TIMEOUT_S = 30
MAX_RESPONSE_CHARS = 160_000

_PAGINATION_PROPS: dict[str, Any] = {
    "limit": {
        "type": "integer",
        "description": "Maximum number of items to return (default 25, max 100).",
        "minimum": 1,
        "maximum": 100,
    },
    "offset": {
        "type": "integer",
        "description": "Number of items to skip for pagination (default 0).",
        "minimum": 0,
    },
}


def _params(props: dict[str, Any] | None = None) -> dict[str, Any]:
    return {
        "type": "object",
        "properties": props or {},
        "required": [],
    }


#: (tool_name, api_subpath, description, parameters_schema)
TOOL_SPECS: tuple[tuple[str, str, str, dict[str, Any]], ...] = (
    (
        "moddog_get_server_info",
        "me",
        "Get the connected Discord server's name, plan, API key scopes, and remaining rate limit.",
        _params(),
    ),
    (
        "moddog_list_flags",
        "flags",
        "List pending moderation flags waiting in the server's flag queue (requires moderation scope).",
        _params(_PAGINATION_PROPS),
    ),
    (
        "moddog_list_audit_log",
        "audit",
        "List recent identity-free moderation actions and decisions from the audit log (requires moderation scope).",
        _params({
            **_PAGINATION_PROPS,
            "category": {
                "type": "string",
                "description": "Optional category filter (e.g., spam, harassment, toxicity).",
            },
            "q": {
                "type": "string",
                "description": "Optional text search across action, category, and reason summary.",
            },
        }),
    ),
    (
        "moddog_get_enforcement_status",
        "enforcement",
        "Get the server's enforcement mode (active/shadow), halt status, and raid/nuke protection settings (requires moderation scope).",
        _params(),
    ),
    (
        "moddog_list_member_strikes",
        "members/strikes",
        "List server members and their active conduct points or strikes (requires moderation scope).",
        _params({
            **_PAGINATION_PROPS,
            "q": {
                "type": "string",
                "description": "Optional search query on member name or role.",
            },
            "only_with_strikes": {
                "type": "boolean",
                "description": "When true (default), return only members with active strikes or points.",
            },
        }),
    ),
    (
        "moddog_list_rules",
        "rules",
        "Get the server's imported/custom rules, detection categories, sensitivities, policies, and exemptions (requires rules scope).",
        _params(),
    ),
    (
        "moddog_get_server_status",
        "setup",
        "Get ModDog's setup checklist, monitored channels, and any degraded health conditions (requires rules scope).",
        _params(),
    ),
    (
        "moddog_get_moderation_stats",
        "stats",
        "Get moderation counts (flagged, actioned, awaiting), impact totals, and monthly message quota usage (requires analytics scope).",
        _params(),
    ),
    (
        "moddog_get_community_analytics",
        "analytics",
        "Get community health analytics, activity trends, cohorts, and AI weekly summary (requires analytics scope).",
        _params({
            "range_days": {
                "type": "integer",
                "description": "Number of days to include (default 30, range 1-365).",
                "minimum": 1,
                "maximum": 365,
            },
        }),
    ),
    (
        "moddog_list_campaigns",
        "campaigns",
        "List tracked community campaigns, suggestions, and measured engagement lift (requires analytics scope).",
        _params(_PAGINATION_PROPS),
    ),
    (
        "moddog_list_recommendations",
        "recommendations",
        "Get rule-based moderation and community recommendations for the server (requires analytics scope).",
        _params(),
    ),
    (
        "moddog_list_events",
        "events",
        "List upcoming and past Discord events tracked by ModDog (requires community scope).",
        _params({
            **_PAGINATION_PROPS,
            "status": {
                "type": "string",
                "enum": ["all", "upcoming", "past"],
                "description": "Filter by event timing (default: all).",
            },
        }),
    ),
    (
        "moddog_list_polls",
        "polls",
        "List active and closed ModDog polls along with vote totals and sentiment summaries (requires community scope).",
        _params(_PAGINATION_PROPS),
    ),
    (
        "moddog_list_contests",
        "contests",
        "List ranked image contests, or inspect one contest's entries and voting tally by contest_id (requires community scope).",
        _params({
            **_PAGINATION_PROPS,
            "contest_id": {
                "type": "string",
                "description": "Optional contest ID to fetch detailed results for one contest.",
            },
        }),
    ),
    (
        "moddog_list_giveaways",
        "giveaways",
        "List server giveaways and status without sponsor contacts or private entrant lists (requires community scope).",
        _params({
            **_PAGINATION_PROPS,
            "giveaway_id": {
                "type": "string",
                "description": "Optional giveaway ID to fetch one giveaway's public summary.",
            },
        }),
    ),
    (
        "moddog_list_faq",
        "faq",
        "List Auto FAQ answers, known issues, and open bug reports (requires community scope).",
        _params(_PAGINATION_PROPS),
    ),
    (
        "moddog_get_bot_audit",
        "bots",
        "Get the server's bot security audit, permission risks, and safety scores (requires community scope).",
        _params(),
    ),
)


def _normalize_base_url(raw: str | None) -> str:
    url = (raw or DEFAULT_BASE_URL).strip().rstrip("/")
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return DEFAULT_BASE_URL
    return url


def _resolve_timeout(ctx: Any) -> int:
    try:
        val = int(ctx.get_config("timeout", DEFAULT_TIMEOUT_S))
        return max(5, min(120, val))
    except (TypeError, ValueError, AttributeError):
        return DEFAULT_TIMEOUT_S


def _resolve_base_url(ctx: Any) -> str:
    env_url = os.environ.get("MODDOG_BASE_URL")
    if env_url and env_url.strip():
        return _normalize_base_url(env_url)
    try:
        cfg_url = ctx.get_config("base_url", DEFAULT_BASE_URL)
    except Exception:
        cfg_url = DEFAULT_BASE_URL
    return _normalize_base_url(cfg_url)


def _format_query(args: dict[str, Any] | None) -> str:
    if not isinstance(args, dict) or not args:
        return ""
    pairs: list[tuple[str, str]] = []
    for k, v in args.items():
        if v is None or v == "":
            continue
        if isinstance(v, bool):
            pairs.append((str(k), "true" if v else "false"))
        else:
            pairs.append((str(k), str(v)))
    return urllib.parse.urlencode(pairs)


def _call_moddog(ctx: Any, subpath: str, args: dict[str, Any] | None) -> str:
    api_key = (os.environ.get("MODDOG_API_KEY") or "").strip()
    if not api_key:
        return json.dumps({
            "error": "missing_api_key",
            "message": (
                "MODDOG_API_KEY is not set. Create a read-only key under "
                "Administration > API & MCP in your ModDog dashboard and set "
                "MODDOG_API_KEY in Hermes."
            ),
        })

    base_url = _resolve_base_url(ctx)
    timeout = _resolve_timeout(ctx)
    qs = _format_query(args)
    url = f"{base_url}/api/v1/{subpath}" + (f"?{qs}" if qs else "")
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Accept": "application/json",
            "User-Agent": "moddog-hermes-plugin/1.0.0",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            if len(raw) > MAX_RESPONSE_CHARS:
                raw = raw[:MAX_RESPONSE_CHARS] + "\n... (truncated; pass a smaller limit)"
            return raw
    except urllib.error.HTTPError as exc:
        body = ""
        try:
            body = exc.read().decode("utf-8", errors="replace")
            parsed = json.loads(body)
            if isinstance(parsed, dict):
                return json.dumps({"status": exc.code, **parsed})
        except Exception:
            pass
        return json.dumps({
            "status": exc.code,
            "error": "http_error",
            "message": body[:300] or f"ModDog API returned HTTP {exc.code}.",
        })
    except urllib.error.URLError as exc:
        return json.dumps({
            "error": "network_error",
            "message": f"Could not reach ModDog at {base_url}: {exc.reason}",
        })


def _has_api_key() -> bool:
    return bool((os.environ.get("MODDOG_API_KEY") or "").strip())


def register(ctx: Any) -> None:
    """Hermes Agent plugin entrypoint."""
    for tool_name, subpath, description, params_schema in TOOL_SPECS:
        def _make_handler(ep: str):
            def _handle(args: dict[str, Any] | None = None) -> str:
                return _call_moddog(ctx, ep, args)
            return _handle

        ctx.register_tool(
            name=tool_name,
            toolset="moddog",
            schema={
                "name": tool_name,
                "description": description,
                "parameters": params_schema,
            },
            handler=_make_handler(subpath),
            check_fn=_has_api_key,
            requires_env=["MODDOG_API_KEY"],
            description=description,
        )
