#!/usr/bin/env python3
"""
Export public topics + posts from a Discourse forum (default: forum.tecommons.org)
into source-native raw JSON under raw/discourse/.

Public read endpoints are used; no credentials are required for public categories.
An optional API key/username (read-only) raises rate limits and can read restricted
categories you are entitled to. Private categories are out of scope by archive policy.

Usage:
  python export_discourse.py --base-url https://forum.tecommons.org --out ../../raw/discourse \\
      --sleep 1.0 [--max-pages 0] [--api-key KEY --api-username system]

Output:
  raw/discourse/topics/<topic_id>.json   (full topic incl. all posts)
  raw/discourse/index.json               (list of discovered topics)

This script only reads public data. Run it yourself; it intentionally performs no
writes back to the forum.
"""
from __future__ import annotations
import argparse
import json
import os
import sys
import time
import urllib.request
import urllib.error

UA = "tec-archive-exporter/1.0 (+https://tecommons.org archival)"


def get_json(url: str, args, attempt: int = 0):
    headers = {"User-Agent": UA, "Accept": "application/json"}
    if args.api_key:
        headers["Api-Key"] = args.api_key
        headers["Api-Username"] = args.api_username
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 429 and attempt < 6:
            wait = min(60, 2 ** attempt * 5)
            print(f"  rate-limited (429); backing off {wait}s", file=sys.stderr)
            time.sleep(wait)
            return get_json(url, args, attempt + 1)
        raise


def discover_topics(args) -> list[dict]:
    """Enumerate topics via /latest.json pagination."""
    topics, page = [], 0
    seen = set()
    while True:
        url = f"{args.base_url}/latest.json?no_definitions=true&page={page}"
        data = get_json(url, args)
        batch = data.get("topic_list", {}).get("topics", [])
        if not batch:
            break
        for t in batch:
            if t["id"] not in seen:
                seen.add(t["id"])
                topics.append({"id": t["id"], "title": t.get("title"), "slug": t.get("slug"),
                               "category_id": t.get("category_id"), "posts_count": t.get("posts_count")})
        print(f"  page {page}: +{len(batch)} (total {len(topics)})")
        page += 1
        if args.max_pages and page >= args.max_pages:
            break
        time.sleep(args.sleep)
    return topics


def fetch_topic(topic_id: int, args) -> dict:
    """Fetch a topic and ALL its posts (paginating post_stream.stream in chunks of 20)."""
    data = get_json(f"{args.base_url}/t/{topic_id}.json", args)
    stream = data.get("post_stream", {}).get("stream", [])
    have = {p["id"] for p in data.get("post_stream", {}).get("posts", [])}
    missing = [pid for pid in stream if pid not in have]
    extra_posts = []
    for i in range(0, len(missing), 20):
        chunk = missing[i:i + 20]
        qs = "&".join(f"post_ids[]={pid}" for pid in chunk)
        more = get_json(f"{args.base_url}/t/{topic_id}/posts.json?{qs}", args)
        extra_posts.extend(more.get("post_stream", {}).get("posts", []))
        time.sleep(args.sleep)
    if extra_posts:
        data["post_stream"]["posts"].extend(extra_posts)
    return data


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="https://forum.tecommons.org")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "..", "raw", "discourse"))
    ap.add_argument("--sleep", type=float, default=1.0, help="seconds between requests (be polite)")
    ap.add_argument("--max-pages", type=int, default=0, help="cap topic-list pages (0 = all)")
    ap.add_argument("--api-key", default=os.environ.get("DISCOURSE_API_KEY"))
    ap.add_argument("--api-username", default=os.environ.get("DISCOURSE_API_USERNAME", "system"))
    args = ap.parse_args()
    args.base_url = args.base_url.rstrip("/")

    topics_dir = os.path.join(args.out, "topics")
    os.makedirs(topics_dir, exist_ok=True)

    print("Discovering topics...")
    topics = discover_topics(args)
    with open(os.path.join(args.out, "index.json"), "w", encoding="utf-8") as fh:
        json.dump({"base_url": args.base_url, "count": len(topics), "topics": topics}, fh, indent=2)
    print(f"Discovered {len(topics)} topics. Fetching posts...")

    for i, t in enumerate(topics, 1):
        dest = os.path.join(topics_dir, f"{t['id']}.json")
        if os.path.exists(dest):
            continue
        try:
            full = fetch_topic(t["id"], args)
            with open(dest, "w", encoding="utf-8") as fh:
                json.dump(full, fh, ensure_ascii=False)
        except Exception as e:  # keep going; log the gap
            print(f"  topic {t['id']} failed: {e}", file=sys.stderr)
        if i % 25 == 0:
            print(f"  {i}/{len(topics)} topics fetched")
        time.sleep(args.sleep)
    print("Done. Raw topics in", topics_dir)


if __name__ == "__main__":
    main()
