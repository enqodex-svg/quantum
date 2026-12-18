#!/usr/bin/env python3
"""Phase 3 research pipeline: fetch, verify, dedupe, classify, and prepare summaries.

This script never publishes anything. It writes a review queue and a daily digest.
Human review is required before an item can move to the approved feed.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
USER_AGENT = "EnqodexQuantum/1.0 (mailto:enqodex@gmail.com)"
TODAY = dt.datetime.now(dt.timezone.utc).date()

QUANTUM_TERMS = [
    "quantum", "qubit", "qubits", "superposition", "entanglement", "tunneling",
    "quantum computing", "quantum information", "quantum communication",
    "quantum cryptography", "quantum sensing", "quantum metrology",
    "decoherence", "bell", "schrodinger", "shor", "quantum advantage",
    "quantum error correction", "topological", "photon", "photonic",
    "spin", "qubit", "quantum network", "quantum repeat",
]

TOPIC_RULES: list[tuple[str, list[str]]] = [
    ("quantum computing", ["qubit", "qubits", "quantum computing", "quantum algorithm", "quantum circuit", "quantum information", "superposition", "error correction", "fault-tolerant", "quantum advantage"]),
    ("quantum communication", ["quantum key distribution", "qkd", "teleportation", "quantum cryptography", "quantum network", "quantum repeat", "secret-key", "bosonic channel"]),
    ("quantum sensing", ["quantum sensing", "quantum metrology", "interferometer", "gravimeter", "magnetometer", "quantum clock", "sensing"]),
    ("foundations", ["bell", "entanglement", "decoherence", "hidden variable", "contextuality", "measurement problem", "interpretation"]),
    ("quantum thermodynamics", ["quantum thermodynamics", "quantum heat", "work extraction", "refrigerator"]),
    ("quantum simulation", ["quantum simulation", "tensor network", "spin ice", "adiabatic quantum"]),
    ("quantum chemistry & materials", ["quantum chemistry", "molecule", "material", "superconduct", "catalysis", "band structure", "perovskite"]),
    ("quantum optics", ["photon", "photonic", "optics", "laser", "cavity", "orbital angular momentum"]),
]


def e(value: Any) -> str:
    return html.escape(str(value), quote=True)


def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def iso_date(value: str | None) -> str:
    if not value:
        return ""
    return str(value)[:10]


def fetch_bytes(url: str, timeout: int = 30) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def fetch_json(url: str, timeout: int = 30) -> dict[str, Any]:
    return json.loads(fetch_bytes(url, timeout=timeout).decode("utf-8"))


def reconstruct_abstract(index: dict[str, list[int]] | None) -> str:
    if not index:
        return ""
    positions: list[tuple[int, str]] = []
    for word, offsets in index.items():
        for offset in offsets:
            positions.append((int(offset), word))
    return " ".join(word for _, word in sorted(positions))


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def dedupe_key(record: dict[str, Any]) -> str:
    if record.get("doi"):
        return "doi:" + record["doi"].lower()
    return "title:" + normalize_title(record.get("title", "")) + ":" + record.get("date", "")


def slugify(title: str, fallback: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return (slug[:80] or fallback)[:80]


def classify(text: str) -> list[str]:
    haystack = text.lower()
    scores: list[tuple[int, str]] = []
    for topic, terms in TOPIC_RULES:
        score = sum(1 for term in terms if term in haystack)
        if score:
            scores.append((score, topic))
    if not scores:
        return ["quantum information"]
    scores.sort(reverse=True)
    return [topic for _, topic in scores[:2]]


def relevance(text: str) -> int:
    haystack = text.lower()
    return sum(1 for term in QUANTUM_TERMS if term in haystack)


def split_sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if len(part.strip()) > 40]


def truncate(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    return text[: limit - 1].rsplit(" ", 1)[0] + "…"


def extractive_summaries(abstract: str) -> tuple[str, str, str]:
    parts = split_sentences(abstract)
    beginner = " ".join(parts[:2]) or abstract[:700]
    technical = " ".join(parts[:3]) or abstract[:900]
    return truncate(beginner, 1100), truncate(technical, 1600), "extractive_fallback"


def llm_summaries(record: dict[str, str]) -> tuple[str, str, str, str, str, str] | None:
    """Optional OpenAI-compatible chat completion.

    Set LLM_API_KEY and optionally LLM_BASE_URL / LLM_MODEL. If no key is
    configured, or the call fails, the pipeline falls back to an extractive
    summary. The response must be JSON with the expected fields.
    """
    api_key = os.getenv("LLM_API_KEY")
    if not api_key:
        return None
    base = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("LLM_MODEL", "gpt-4o-mini")
    prompt = (
        "You are preparing a quantum-physics research digest for editorial review. "
        "Use only the supplied metadata and abstract. Do not invent claims, results, "
        "or applications. Return JSON with keys: beginner_summary, technical_summary, "
        "why_it_matters, applications, key_results. Keep the beginner summary accessible. "
        "If the abstract is insufficient, say that editorial review and the full text are needed.\n\n"
        f"Title: {record['title']}\n"
        f"Source: {record['source']} ({record['type']})\n"
        f"Date: {record['date']}\n"
        f"Abstract: {record['abstract']}"
    )
    body = json.dumps({
        "model": model,
        "temperature": 0.2,
        "response_format": {"type": "json_object"},
        "messages": [{"role": "user", "content": prompt}],
    }).encode("utf-8")
    request = urllib.request.Request(
        base + "/chat/completions",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + api_key,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            payload = json.load(response)
        content = payload["choices"][0]["message"]["content"]
        data = json.loads(content)
        return (
            str(data.get("beginner_summary", ""))[:1400],
            str(data.get("technical_summary", ""))[:2200],
            str(data.get("why_it_matters", "Pending editorial review."))[:800],
            str(data.get("applications", "To be determined during editorial review."))[:800],
            str(data.get("key_results", "See the paper abstract/full text."))[:1000],
            "llm",
        )
    except Exception as error:
        print(f"LLM summary failed; using extractive fallback: {type(error).__name__}", file=sys.stderr)
        return None


def make_record(
    *,
    source: str,
    source_url: str,
    title: str,
    authors: str,
    date: str,
    doi: str | None,
    venue: str,
    kind: str,
    peer_reviewed: bool,
    abstract: str,
    run_id: str,
) -> dict[str, Any] | None:
    title = re.sub(r"\s+", " ", title or "").strip()
    abstract = re.sub(r"\s+", " ", abstract or "").strip()
    if not title or not abstract:
        return None
    haystack = f"{title} {abstract}".lower()
    if relevance(haystack) < 1:
        return None

    key = dedupe_key({
        "doi": doi,
        "title": title,
        "date": date,
    })
    topics = classify(f"{title} {abstract}")
    llm = llm_summaries({
        "title": title,
        "source": source,
        "type": kind,
        "date": date,
        "abstract": abstract,
    })
    if llm:
        beginner, technical, why, applications, key_results, method = llm
        ai_generated = True
    else:
        beginner, technical, method = extractive_summaries(abstract)
        why = "Pending editorial review; the pipeline has not independently assessed significance."
        applications = "To be determined during editorial review."
        key_results = "See the paper abstract and full text; the pipeline has not independently verified results."
        ai_generated = False

    checks = []
    if len(abstract) >= 200:
        checks.append("abstract present")
    if doi:
        checks.append("DOI present")
    if source_url:
        checks.append("source link present")
    verification = "metadata verified; abstract present" if checks else "needs review"
    if not peer_reviewed:
        verification += "; preprint, not peer-reviewed"

    return {
        "id": "",
        "slug": "",
        "title": title,
        "authors": authors or "Unknown authors",
        "date": date or TODAY.isoformat(),
        "source": source,
        "venue": venue or source,
        "source_url": source_url,
        "doi": doi or "",
        "type": kind,
        "peer_reviewed": peer_reviewed,
        "level": "Intermediate",
        "topics": topics,
        "abstract": abstract,
        "beginner_summary": beginner,
        "technical_summary": technical,
        "why_it_matters": why,
        "applications": applications,
        "key_results": key_results,
        "references": [f"{source}: {source_url}"],
        "summary_method": method,
        "ai_generated": ai_generated,
        "verification": verification,
        "status": "pending_review",
        "run_id": run_id,
        "dedupe_key": key,
    }


def fetch_arxiv(days: int, max_results: int) -> list[dict[str, Any]]:
    start = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).strftime("%Y%m%d%H%M")
    end = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d%H%M")
    query = f"cat:quant-ph AND submittedDate:[{start} TO {end}]"
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode({
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    })
    root = ET.fromstring(fetch_bytes(url))
    ns = {"a": "http://www.w3.org/2005/Atom"}
    records: list[dict[str, Any]] = []
    for entry in root.findall("a:entry", ns):
        arxiv_id = (entry.findtext("a:id", default="", namespaces=ns) or "").split("/abs/")[-1]
        doi_el = entry.find("{http://arxiv.org/schemas/atom}doi")
        doi = (doi_el.text or "").strip() if doi_el is not None else None
        authors = "; ".join(
            author.findtext("a:name", default="", namespaces=ns)
            for author in entry.findall("a:author", ns)
        )
        records.append({
            "source": "arXiv",
            "source_url": f"https://arxiv.org/abs/{arxiv_id}",
            "title": entry.findtext("a:title", default="", namespaces=ns) or "",
            "authors": authors,
            "date": iso_date(entry.findtext("a:published", default="", namespaces=ns)),
            "doi": doi or None,
            "venue": "arXiv",
            "kind": "Preprint",
            "peer_reviewed": False,
            "abstract": entry.findtext("a:summary", default="", namespaces=ns) or "",
        })
    return records


def fetch_openalex(days: int, max_results: int) -> list[dict[str, Any]]:
    start = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).date().isoformat()
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({
        "search": "quantum",
        "filter": f"from_publication_date:{start},to_publication_date:{TODAY.isoformat()},type:article",
        "per-page": max_results,
        "sort": "publication_date:desc",
    })
    payload = fetch_json(url)
    records: list[dict[str, Any]] = []
    for work in payload.get("results", []):
        date = iso_date(work.get("publication_date"))
        if not date or date > TODAY.isoformat():
            continue
        doi = (work.get("doi") or "").replace("https://doi.org/", "").strip() or None
        source = (work.get("primary_location") or {}).get("source") or {}
        venue = source.get("display_name") if isinstance(source, dict) else None
        landing = (work.get("primary_location") or {}).get("landing_page_url") if isinstance(work.get("primary_location"), dict) else None
        source_url = f"https://doi.org/{doi}" if doi else (landing or work.get("id") or "")
        authors = "; ".join(
            (author.get("author") or {}).get("display_name", "")
            for author in work.get("authorships", [])
            if isinstance(author, dict)
        )
        work_type = work.get("type") or "article"
        kind = "Peer-reviewed article" if work_type == "article" else "Other"
        records.append({
            "source": "OpenAlex",
            "source_url": source_url,
            "title": work.get("title") or "",
            "authors": authors,
            "date": date,
            "doi": doi,
            "venue": venue or "OpenAlex",
            "kind": kind,
            "peer_reviewed": work_type == "article",
            "abstract": reconstruct_abstract(work.get("abstract_inverted_index")),
        })
    return records


def load_json(name: str, default: Any) -> Any:
    path = DATA / name
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return default


def write_json(name: str, value: Any) -> None:
    (DATA / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Phase 3 research pipeline.")
    parser.add_argument("--days", type=int, default=14, help="Lookback window in days (default: 14).")
    parser.add_argument("--limit", type=int, default=20, help="Maximum new items per run (default: 20).")
    parser.add_argument("--sources", default="arxiv,openalex", help="Comma-separated sources: arxiv,openalex.")
    args = parser.parse_args()

    DATA.mkdir(parents=True, exist_ok=True)
    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    queue_data = load_json("research_review_queue.json", {"items": []})
    approved = load_json("research_approved.json", [])
    approved_list = approved if isinstance(approved, list) else []
    approved_ids = {item.get("id") for item in approved_list if isinstance(item, dict) and item.get("id")}
    approved_dois = {str(item.get("doi")) for item in approved_list if isinstance(item, dict) and item.get("doi")}
    approved_keys = {item.get("dedupe_key") for item in approved_list if isinstance(item, dict) and item.get("dedupe_key")}
    approved_slugs = {item.get("slug") for item in approved_list if isinstance(item, dict) and item.get("slug")}
    digest_data = load_json("research_digest.json", {"items": []})
    existing_digest_items = digest_data.get("items", []) if isinstance(digest_data.get("items", []), list) else []

    def digest_identity(item: Any) -> str:
        if not isinstance(item, dict):
            return ""
        return (
            item.get("id")
            or item.get("dedupe_key")
            or (str(item.get("doi")) if item.get("doi") else "")
            or item.get("slug")
            or ""
        )

    def is_approved(item: Any) -> bool:
        if not isinstance(item, dict):
            return False
        return bool(
            (item.get("id") and item.get("id") in approved_ids)
            or (item.get("doi") and str(item.get("doi")) in approved_dois)
            or (item.get("dedupe_key") and item.get("dedupe_key") in approved_keys)
            or (item.get("slug") and item.get("slug") in approved_slugs)
        )

    pending_items = [item for item in queue_data.get("items", []) if isinstance(item, dict) and not is_approved(item)]
    existing_keys = {item.get("dedupe_key") for item in pending_items if item.get("dedupe_key")}
    existing_slugs = approved_slugs | {item.get("slug") for item in pending_items if item.get("slug")}

    sources = [s.strip().lower() for s in args.sources.split(",") if s.strip()]
    fetched: list[dict[str, Any]] = []
    for source in sources:
        try:
            if source == "arxiv":
                fetched.extend(fetch_arxiv(args.days, max(20, args.limit * 2)))
            elif source == "openalex":
                fetched.extend(fetch_openalex(args.days, max(20, args.limit * 2)))
            else:
                print(f"Unknown source: {source}", file=sys.stderr)
        except Exception as error:
            print(f"Source {source} failed: {type(error).__name__}: {error}", file=sys.stderr)

    new_items: list[dict[str, Any]] = []
    seen = set(existing_keys) | approved_keys | approved_dois
    for raw in fetched:
        record = make_record(
            source=raw["source"],
            source_url=raw["source_url"],
            title=raw["title"],
            authors=raw["authors"],
            date=raw["date"],
            doi=str(raw.get("doi")) if raw.get("doi") else None,
            venue=raw.get("venue"),
            kind=raw["kind"],
            peer_reviewed=raw["peer_reviewed"],
            abstract=raw["abstract"],
            run_id=run_id,
        )
        if not record:
            continue
        record_doi = str(record.get("doi")) if record.get("doi") else None
        if record_doi and record_doi in approved_dois:
            continue
        key = record["dedupe_key"]
        if key in seen:
            continue
        seen.add(key)
        source_key = re.sub(r"[^a-z0-9]+", "", record["source"].lower())[:8]
        record["id"] = source_key + "-" + hashlib.sha256(key.encode("utf-8")).hexdigest()[:8]
        base_slug = slugify(record["title"], "research")
        slug = base_slug
        suffix = 2
        while slug in existing_slugs or any(item["slug"] == slug for item in new_items):
            slug = f"{base_slug}-{suffix}"
            suffix += 1
        record["slug"] = slug
        new_items.append(record)

    new_items.sort(key=lambda item: item.get("date", ""), reverse=True)
    new_items = new_items[: args.limit]

    queue_items = pending_items + new_items
    # Keep the newest 200 pending items so the queue does not silently bury
    # recent work; older items should be reviewed or rejected first.
    if len(queue_items) > 200:
        print("Queue capped to the 200 newest items; review or reject older items first.")
        queue_items = queue_items[-200:]
    write_json("research_review_queue.json", {
        "generated_at": now_utc().isoformat(),
        "run_id": run_id,
        "items": queue_items,
    })
    merged_digest_items = list(existing_digest_items)
    digest_seen = {digest_identity(item) for item in merged_digest_items if digest_identity(item)}
    for item in approved_list:
        key = digest_identity(item)
        if key and key not in digest_seen:
            approved_copy = dict(item)
            approved_copy["status"] = "approved"
            merged_digest_items.append(approved_copy)
            digest_seen.add(key)
    for item in new_items:
        key = digest_identity(item)
        if key and key not in digest_seen:
            merged_digest_items.append(item)
            digest_seen.add(key)
    if len(merged_digest_items) > 200:
        merged_digest_items = merged_digest_items[-200:]
    write_json("research_digest.json", {
        "generated_at": now_utc().isoformat(),
        "run_id": run_id,
        "count": len(merged_digest_items),
        "items": merged_digest_items,
        "sources": sorted({item["source"] for item in merged_digest_items}),
        "summary_methods": {
            method: sum(1 for item in merged_digest_items if item["summary_method"] == method)
            for method in sorted({item["summary_method"] for item in merged_digest_items})
        },
    })

    print(f"Run {run_id}: {len(new_items)} new pending item(s); queue: {len(queue_items)}")
    for item in new_items:
        print(f"- [{item['type']}] {item['title'][:110]}")
    if not new_items:
        print("No new eligible items in this run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())