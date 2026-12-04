from __future__ import annotations

import json
import re
import time
from typing import Any
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

from orca_openclaw.core.run_store import (
    append_event,
    run_exists,
    write_registered_artifact_json,
)
from orca_openclaw.core.tool_result import artifact, result


BOUNDARY = (
    "Wikipedia is background only. Use query_literature_guidance or "
    "ingest_literature_papers for peer-reviewed method evidence, "
    "query_orca_manual_kg for ORCA syntax/version, and calculations for results."
)

MAX_TOPICS = 3
MAX_PAGES_PER_TOPIC = 2
MAX_TOPIC_CHARS = 200
MAX_ARTIFACT_EXTRACT_CHARS = 1_200
MAX_PROMPT_SUMMARY_CHARS = 480
MAX_PROMPT_TITLE_CHARS = 180
MAX_PAGE_URL_CHARS = 1_024
MAX_TOOL_RESPONSE_CHARS = 9_000
MAX_HTTP_RESPONSE_BYTES = 500_000
NETWORK_TIMEOUT_SECONDS = 8

_LANGUAGE = re.compile(r"^[a-z]{2,12}(?:-[a-z0-9]{1,12}){0,2}$")


def _clip(value: Any, limit: int) -> str:
    text = " ".join(str(value or "").split())
    if len(text) <= limit:
        return text
    return text[: max(0, limit - 1)].rstrip() + "…"


def _validate_inputs(topics: Any, language: Any) -> tuple[list[str], str]:
    if not isinstance(topics, list) or not 1 <= len(topics) <= MAX_TOPICS:
        raise ValueError("topics must be a list containing 1 to 3 search topics.")

    clean_topics: list[str] = []
    for value in topics:
        if not isinstance(value, str):
            raise ValueError("Each Wikipedia topic must be a string.")
        topic = value.strip()
        if not topic:
            raise ValueError("Wikipedia topics must not be empty.")
        if len(topic) > MAX_TOPIC_CHARS:
            raise ValueError(f"Each Wikipedia topic must be {MAX_TOPIC_CHARS} characters or fewer.")
        clean_topics.append(topic)

    clean_language = str(language or "").strip()
    if not _LANGUAGE.fullmatch(clean_language):
        raise ValueError(
            "language must be a lowercase Wikipedia language code such as 'en', 'zh', or 'zh-min-nan'."
        )
    return clean_topics, clean_language


def _api_url(language: str) -> str:
    # The caller supplies only a tightly validated subdomain. Scheme, parent
    # domain, path, and every request parameter remain owned by this tool.
    return f"https://{language}.wikipedia.org/w/api.php"


def _page_url_is_expected(value: str, language: str) -> bool:
    parsed = urlsplit(value)
    return parsed.scheme == "https" and parsed.hostname == f"{language}.wikipedia.org"


def _fetch_topic(topic: str, language: str) -> list[dict[str, Any]]:
    params = {
        "action": "query",
        "format": "json",
        "formatversion": "2",
        "generator": "search",
        "gsrsearch": topic,
        "gsrnamespace": "0",
        "gsrlimit": str(MAX_PAGES_PER_TOPIC),
        "prop": "extracts|info|revisions",
        "exintro": "1",
        "explaintext": "1",
        "exchars": str(MAX_ARTIFACT_EXTRACT_CHARS),
        "inprop": "url",
        "rvprop": "ids|timestamp",
        "redirects": "1",
    }
    request = Request(
        _api_url(language) + "?" + urlencode(params),
        headers={
            "Accept": "application/json",
            "User-Agent": (
                "ORCA-OpenClaw/0.7.1 "
                "(https://github.com/Dahuluhua/chem-compute; run-scoped background lookup)"
            ),
        },
    )
    with urlopen(request, timeout=NETWORK_TIMEOUT_SECONDS) as response:
        raw = response.read(MAX_HTTP_RESPONSE_BYTES + 1)
    if len(raw) > MAX_HTTP_RESPONSE_BYTES:
        raise ValueError("Wikipedia API response exceeded the configured byte limit.")

    payload = json.loads(raw.decode("utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("Wikipedia API returned a non-object response.")
    if isinstance(payload.get("error"), dict):
        error = payload["error"]
        raise ValueError(
            "Wikipedia API error: "
            + _clip(error.get("info") or error.get("code") or "unknown error", 240)
        )

    query = payload.get("query")
    if query is None:
        return []
    if not isinstance(query, dict):
        raise ValueError("Wikipedia API returned an invalid query result.")
    raw_pages = query.get("pages", [])
    if not isinstance(raw_pages, list):
        raise ValueError("Wikipedia API returned an invalid page list.")

    def page_order(page: Any) -> int:
        try:
            return int(page.get("index", 1_000_000)) if isinstance(page, dict) else 1_000_000
        except (TypeError, ValueError):
            return 1_000_000

    pages: list[dict[str, Any]] = []
    for raw_page in sorted(raw_pages, key=page_order)[:MAX_PAGES_PER_TOPIC]:
        if not isinstance(raw_page, dict) or raw_page.get("missing"):
            continue
        title = _clip(raw_page.get("title"), 300)
        fullurl = str(raw_page.get("fullurl") or "").strip()
        revisions = raw_page.get("revisions")
        revision = revisions[0] if isinstance(revisions, list) and revisions else {}
        if (
            not title
            or len(fullurl) > MAX_PAGE_URL_CHARS
            or not _page_url_is_expected(fullurl, language)
        ):
            raise ValueError("Wikipedia API returned a page without an expected canonical URL.")
        if not isinstance(revision, dict) or revision.get("revid") is None or not revision.get("timestamp"):
            raise ValueError("Wikipedia API returned a page without revision metadata.")
        revision_id = revision["revid"]
        if isinstance(revision_id, bool) or not isinstance(revision_id, int) or revision_id < 1:
            raise ValueError("Wikipedia API returned an invalid revision id.")
        pages.append(
            {
                "title": title,
                "extract": _clip(raw_page.get("extract"), MAX_ARTIFACT_EXTRACT_CHARS),
                "url": fullurl,
                "revision_id": revision_id,
                "revision_timestamp": _clip(revision["timestamp"], 64),
            }
        )
    return pages


def _prompt_results(query_results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    compact: list[dict[str, Any]] = []
    for query_result in query_results:
        row: dict[str, Any] = {
            "topic": _clip(query_result.get("topic"), MAX_TOPIC_CHARS),
            "status": query_result.get("status"),
            "pages": [],
        }
        for page in query_result.get("pages") or []:
            row["pages"].append(
                {
                    "title": _clip(page.get("title"), MAX_PROMPT_TITLE_CHARS),
                    "summary": _clip(page.get("extract"), MAX_PROMPT_SUMMARY_CHARS),
                    "url": page.get("url"),
                    "revision_id": page.get("revision_id"),
                    "revision_timestamp": _clip(page.get("revision_timestamp"), 64),
                }
            )
        if query_result.get("error"):
            row["error"] = _clip(query_result["error"], 240)
        compact.append(row)
    return compact


def _fit_response(payload: dict[str, Any]) -> dict[str, Any]:
    """Keep the complete page metadata while bounding prompt-facing prose."""

    rendered = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    if len(rendered) <= MAX_TOOL_RESPONSE_CHARS:
        return payload

    data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
    for query_result in data.get("results") or []:
        for page in query_result.get("pages") or []:
            page["summary"] = _clip(page.get("summary"), 120)
    rendered = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    if len(rendered) <= MAX_TOOL_RESPONSE_CHARS:
        return payload

    omitted = 0
    for query_result in data.get("results") or []:
        pages = query_result.get("pages") or []
        if len(pages) > 1:
            omitted += len(pages) - 1
            query_result["pages"] = pages[:1]
    if omitted:
        data["prompt_pages_omitted"] = omitted
        data["prompt_pages_omitted_reason"] = "Full bounded results remain in the registered artifact."
    return payload


def query_wikipedia_background_tool(
    run_id: str,
    topics: list[str],
    language: str = "en",
) -> dict:
    """Retrieve small, revision-pinned Wikipedia introductions for background context."""

    if not run_id or not run_exists(run_id):
        return result(
            "failed",
            "A current initialized ORCA run is required for Wikipedia background lookup. Call create_orca_run first.",
        )

    try:
        clean_topics, clean_language = _validate_inputs(topics, language)
    except ValueError as exc:
        append_event(
            run_id,
            {"tool": "query_wikipedia_background", "status": "failed", "reason": str(exc)},
        )
        return result("failed", str(exc), run_id=run_id, boundary=BOUNDARY)

    query_results: list[dict[str, Any]] = []
    for topic in clean_topics:
        try:
            pages = _fetch_topic(topic, clean_language)
            query_results.append(
                {"topic": topic, "status": "completed" if pages else "missing", "pages": pages}
            )
        except (OSError, UnicodeError, ValueError) as exc:
            query_results.append(
                {
                    "topic": topic,
                    "status": "failed",
                    "pages": [],
                    "error": f"{type(exc).__name__}: {_clip(exc, 220)}",
                }
            )

    failed_topics = [item["topic"] for item in query_results if item["status"] == "failed"]
    missing_topics = [item["topic"] for item in query_results if item["status"] == "missing"]
    page_count = sum(len(item["pages"]) for item in query_results)
    tool_status = "failed" if failed_topics else ("completed" if page_count else "missing")
    retrieved_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    artifact_payload = {
        "schema_version": "orca.wikipedia-background.v1",
        "source": "Wikipedia via the MediaWiki Action API",
        "language": clean_language,
        "retrieved_at": retrieved_at,
        "topics": clean_topics,
        "queries": query_results,
        "boundary": BOUNDARY,
    }
    stamp = f"{time.strftime('%Y%m%d_%H%M%S', time.gmtime())}_{time.time_ns() % 1_000_000_000:09d}"
    relpath = f"background/wikipedia_{stamp}.json"
    try:
        registered = write_registered_artifact_json(
            run_id,
            kind="wikipedia_background",
            relpath=relpath,
            data=artifact_payload,
            name=f"wikipedia_{stamp}.json",
            metadata={
                "source": "wikipedia",
                "language": clean_language,
                "topic_count": len(clean_topics),
                "page_count": page_count,
            },
        )
    except (OSError, ValueError) as exc:
        append_event(
            run_id,
            {
                "tool": "query_wikipedia_background",
                "status": "failed",
                "reason": "artifact_write_failed",
                "error_type": type(exc).__name__,
            },
        )
        return result(
            "failed",
            f"Wikipedia lookup finished, but its run artifact could not be registered: {exc}",
            run_id=run_id,
            results=_prompt_results(query_results),
            boundary=BOUNDARY,
        )

    append_event(
        run_id,
        {
            "tool": "query_wikipedia_background",
            "status": tool_status,
            "language": clean_language,
            "topic_count": len(clean_topics),
            "page_count": page_count,
            "failed_topic_count": len(failed_topics),
        },
    )

    if tool_status == "failed":
        summary = (
            "One or more Wikipedia API queries failed; partial results, if any, "
            "are preserved below and in the run artifact."
        )
    elif tool_status == "missing":
        summary = "Wikipedia returned no matching pages for the requested background topics."
    else:
        summary = "Retrieved revision-pinned Wikipedia introductions for background orientation."

    response = result(
        tool_status,
        summary,
        run_id=run_id,
        artifacts=[artifact(registered["kind"], registered["relpath"], registered.get("name"))],
        language=clean_language,
        retrieved_at=retrieved_at,
        results=_prompt_results(query_results),
        page_count=page_count,
        missing_topics=missing_topics,
        failed_topics=failed_topics,
        boundary=BOUNDARY,
    )
    response = _fit_response(response)
    if len(json.dumps(response, ensure_ascii=False, separators=(",", ":"))) > MAX_TOOL_RESPONSE_CHARS:
        raise RuntimeError("Wikipedia prompt response exceeded its internal character limit.")
    return response
