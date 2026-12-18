#!/usr/bin/env python3
"""Editorial review CLI for the Phase 3 research queue.

Example:
    python3 review.py list
    python3 review.py approve <id> --note "Reviewed; safe to publish"
    python3 review.py reject <id> --note "Not suitable"

Approved items move to data/research_approved.json and can be built into the
public research pages. Rejected items move to data/research_rejected.json.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
QUEUE = DATA / "research_review_queue.json"
APPROVED = DATA / "research_approved.json"
REJECTED = DATA / "research_rejected.json"


def load(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return default


def save(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def find_item(items: list[dict[str, Any]], item_id: str) -> tuple[int, dict[str, Any]] | None:
    for index, item in enumerate(items):
        if item.get("id") == item_id:
            return index, item
    return None


def stamp_review(item: dict[str, Any], note: str) -> None:
    item["status"] = "approved"
    item["reviewed_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    item["reviewed_by"] = "Nikhil Gupta"
    item["review_note"] = note


def update_digest_for_approval(approved_ids: set[str], note: str) -> None:
    path = DATA / "research_digest.json"
    if not path.exists():
        return
    digest = load(path, {})
    items = digest.get("items", [])
    if not isinstance(items, list):
        return
    approved_items = [item for item in load(APPROVED, []) if isinstance(item, dict)]
    existing_ids = {item.get("id") for item in items}
    for item in approved_items:
        item_id = item.get("id")
        if item_id in approved_ids and item_id not in existing_ids:
            approved_copy = dict(item)
            stamp_review(approved_copy, note)
            items.append(approved_copy)
            existing_ids.add(item_id)
    for item in items:
        if item.get("id") in approved_ids:
            stamp_review(item, note)
    digest["approved_count"] = sum(1 for item in items if item.get("status") == "approved")
    digest["pending_count"] = sum(1 for item in items if item.get("status") != "approved")
    digest["count"] = len(items)
    save(path, digest)


def main() -> int:
    parser = argparse.ArgumentParser(description="Review Phase 3 research queue items.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="List pending review items.")

    approve = sub.add_parser("approve", help="Approve a pending item.")
    approve.add_argument("item_id")
    approve.add_argument("--note", default="")

    reject = sub.add_parser("reject", help="Reject a pending item.")
    reject.add_argument("item_id")
    reject.add_argument("--note", default="")

    approve_all = sub.add_parser("approve-all", help="Approve every pending item.")
    approve_all.add_argument("--note", default="Approved in bulk by owner")

    args = parser.parse_args()

    if args.command == "list":
        queue = load(QUEUE, {"items": []})
        items = queue.get("items", [])
        print(f"Pending review: {len(items)}")
        for item in items:
            print(f"- {item.get('id')} | {item.get('date', '')} | {item.get('type', '')} | {item.get('title', '')[:100]}")
        return 0

    if args.command == "approve-all":
        queue = load(QUEUE, {"items": []})
        items = queue.get("items", [])
        approved = load(APPROVED, [])
        if not isinstance(approved, list):
            approved = []
        approved_ids = set()
        for item in list(items):
            stamp_review(item, args.note)
            approved.append(item)
            approved_ids.add(item.get("id"))
        save(QUEUE, {"generated_at": queue.get("generated_at", ""), "run_id": queue.get("run_id", ""), "items": []})
        save(APPROVED, approved)
        all_approved_ids = {item.get("id") for item in approved if isinstance(item.get("id"), str)}
        update_digest_for_approval(all_approved_ids, args.note)
        print(f"Approved {len(items)} pending item(s). Queue is empty.")
        print("Build with: python3 build.py")
        return 0

    queue = load(QUEUE, {"items": []})
    items = queue.get("items", [])
    found = find_item(items, args.item_id)
    if not found:
        print(f"Not found in pending queue: {args.item_id}", file=sys.stderr)
        return 1
    index, item = found
    del items[index]

    if args.command == "approve":
        item["status"] = "approved"
        item["reviewed_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        item["reviewed_by"] = "Nikhil Gupta"
        item["review_note"] = args.note
        approved = load(APPROVED, [])
        if not isinstance(approved, list):
            approved = []
        approved.append(item)
        save(QUEUE, {"generated_at": queue.get("generated_at", ""), "run_id": queue.get("run_id", ""), "items": items})
        save(APPROVED, approved)
        approved_id = item.get("id")
        update_digest_for_approval({approved_id} if isinstance(approved_id, str) else set(), args.note)
        print(f"Approved: {item.get('title')}")
        print(f"Build with: python3 build.py")
        return 0

    item["status"] = "rejected"
    item["reviewed_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    item["reviewed_by"] = "Nikhil Gupta"
    item["review_note"] = args.note
    rejected = load(REJECTED, [])
    if not isinstance(rejected, list):
        rejected = []
    rejected.append(item)
    save(QUEUE, {"generated_at": queue.get("generated_at", ""), "run_id": queue.get("run_id", ""), "items": items})
    save(REJECTED, rejected)
    print(f"Rejected: {item.get('title')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())