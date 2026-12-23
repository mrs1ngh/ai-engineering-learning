#!/usr/bin/env python3
"""Publish explicitly approved LinkedIn text posts from the repository queue.

Fail-closed behavior:
- Only status=approved is eligible.
- Future scheduled_for entries are skipped.
- Entries with a publication receipt are skipped.
- A receipt is written only after LinkedIn confirms success.
"""
import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

TOKEN = os.environ["LINKEDIN_ACCESS_TOKEN"]
AUTHOR = os.environ["LINKEDIN_AUTHOR_URN"]
VERSION = os.environ["LINKEDIN_VERSION"]


def publish(path: Path) -> bool:
    item = json.loads(path.read_text(encoding="utf-8"))
    if item.get("status") != "approved":
        print(f"SKIP {path.name}: status is not approved")
        return False
    if item.get("published_at") or item.get("linkedin_post_id"):
        print(f"SKIP {path.name}: publication receipt already exists")
        return False

    scheduled_for = datetime.fromisoformat(item["scheduled_for"])
    if scheduled_for.tzinfo is None:
        raise ValueError(f"{path}: scheduled_for must include a timezone offset")
    if scheduled_for.astimezone(timezone.utc) > datetime.now(timezone.utc):
        print(f"SKIP {path.name}: scheduled time has not arrived")
        return False

    commentary = item.get("commentary", "").strip()
    if not commentary or "Draft placeholder" in commentary:
        raise ValueError(f"{path}: commentary is empty or still a placeholder")

    body = {
        "author": AUTHOR,
        "commentary": commentary,
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": []
        },
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False
    }
    request = urllib.request.Request(
        "https://api.linkedin.com/rest/posts",
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "Linkedin-Version": VERSION,
            "X-Restli-Protocol-Version": "2.0.0"
        },
        method="POST"
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            post_id = response.headers.get("x-restli-id", "")
            if response.status not in (200, 201):
                raise RuntimeError(f"Unexpected LinkedIn status: {response.status}")
            item["status"] = "published"
            item["linkedin_post_id"] = post_id
            item["published_at"] = datetime.now(timezone.utc).isoformat()
            path.write_text(json.dumps(item, indent=2) + "\n", encoding="utf-8")
            print(f"PUBLISHED {path.name}: {post_id}")
            return True
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"LinkedIn API returned {exc.code}: {detail}") from exc


if __name__ == "__main__":
    queue = Path("publishing/queue")
    failures = 0
    for entry in sorted(queue.glob("*.json")):
        try:
            publish(entry)
        except Exception as exc:
            failures += 1
            print(f"ERROR {entry.name}: {exc}", file=sys.stderr)
    if failures:
        sys.exit(1)
