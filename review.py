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

    args = parser.parse_args()

    if args.command == "list":
        queue = load(QUEUE, {"items": []})
        items = queue.get("items", [])
        print(f"Pending review: {len(items)}")
        for item in items:
            print(f"- {item.get('id')} | {item.get('date', '')} | {item.get('type', '')} | {item.get('title', '')[:100]}")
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