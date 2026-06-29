#!/usr/bin/env python3
"""
Normalize raw Discourse topic JSON (from export_discourse.py) into de-identified
JSONL datasets that conform to schemas/forum_topic.schema.json and forum_post.schema.json.

- Author handles are pseudonymized (stable salted hash) or redacted.
- Post bodies have names (from a roster), emails, and phone numbers redacted.

Usage:
  TEC_PSEUDONYM_SALT=secret python normalize_discourse.py \\
      --raw ../../raw/discourse --out ../../normalized \\
      --roster ../../meta/redaction_roster.txt --authors hash

Outputs:
  normalized/forum_topics.jsonl
  normalized/forum_posts.jsonl
  meta/manifest_forum.json  (checksums)
"""
from __future__ import annotations
import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from lib.redact import load_roster, build_name_pattern, redact_text, author_ref  # noqa: E402
from lib.io_utils import write_jsonl, write_manifest  # noqa: E402

TAG_RE = re.compile(r"<[^>]+>")


def cooked_to_text(cooked: str) -> str:
    """Very light HTML->text for Discourse 'cooked' field; raw is also retained upstream."""
    if not cooked:
        return ""
    txt = re.sub(r"(?is)<\s*br\s*/?>", "\n", cooked)
    txt = re.sub(r"(?is)</\s*p\s*>", "\n\n", txt)
    txt = TAG_RE.sub("", txt)
    return re.sub(r"\n{3,}", "\n\n", txt).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=os.path.join(os.path.dirname(__file__), "..", "..", "raw", "discourse"))
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "..", "normalized"))
    ap.add_argument("--meta", default=os.path.join(os.path.dirname(__file__), "..", "..", "meta"))
    ap.add_argument("--roster", default=None, help="path to redaction roster (names to strip)")
    ap.add_argument("--authors", choices=["hash", "redact", "keep"], default="hash")
    ap.add_argument("--base-url", default="https://forum.tecommons.org")
    args = ap.parse_args()

    name_pat = build_name_pattern(load_roster(args.roster)) if args.roster else None

    topic_recs, post_recs = [], []
    for path in sorted(glob.glob(os.path.join(args.raw, "topics", "*.json"))):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        tid = data.get("id")
        cat = data.get("category_id")
        posts = data.get("post_stream", {}).get("posts", [])
        topic_recs.append({
            "topic_id": tid,
            "title": data.get("title", ""),
            "slug": data.get("slug", ""),
            "category": str(cat) if cat is not None else "",
            "category_id": cat or 0,
            "tags": data.get("tags", []) or [],
            "created_at": data.get("created_at", ""),
            "last_posted_at": data.get("last_posted_at"),
            "posts_count": data.get("posts_count", len(posts)),
            "views": data.get("views"),
            "author_ref": author_ref(_first_author(posts), args.authors),
            "url": f"{args.base_url}/t/{data.get('slug','')}/{tid}",
        })
        for p in posts:
            post_recs.append({
                "post_id": p.get("id"),
                "topic_id": tid,
                "post_number": p.get("post_number", 1),
                "reply_to_post_number": p.get("reply_to_post_number"),
                "created_at": p.get("created_at", ""),
                "updated_at": p.get("updated_at"),
                "author_ref": author_ref(p.get("username", ""), args.authors),
                "content": redact_text(cooked_to_text(p.get("cooked", "")), name_pat),
                "content_format": "text",
                "reactions": _reaction_count(p),
                "url": f"{args.base_url}/t/{data.get('slug','')}/{tid}/{p.get('post_number',1)}",
            })

    os.makedirs(args.out, exist_ok=True)
    tp = os.path.join(args.out, "forum_topics.jsonl")
    pp = os.path.join(args.out, "forum_posts.jsonl")
    n_t = write_jsonl(tp, topic_recs)
    n_p = write_jsonl(pp, post_recs)
    write_manifest(os.path.join(args.meta, "manifest_forum.json"), [tp, pp])
    print(f"Wrote {n_t} topics, {n_p} posts. Manifest in meta/manifest_forum.json")


def _first_author(posts):
    return posts[0].get("username", "") if posts else ""


def _reaction_count(p):
    acts = p.get("actions_summary") or []
    for a in acts:
        if a.get("id") == 2:  # 'like'
            return a.get("count", 0)
    return None


if __name__ == "__main__":
    main()
