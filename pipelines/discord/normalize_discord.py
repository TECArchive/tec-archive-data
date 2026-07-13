#!/usr/bin/env python3
"""
Normalize raw Discord channel exports (from export_discord.py or DiscordChatExporter
JSON) into de-identified chat_messages.jsonl conforming to schemas/chat_message.schema.json.

Usage:
  TEC_PSEUDONYM_SALT=secret python normalize_discord.py \\
      --raw ../../raw/discord --out ../../normalized \\
      --roster ../../meta/redaction_roster.txt --authors hash
"""
from __future__ import annotations
import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from lib.redact import load_roster, build_name_pattern, redact_text, author_ref  # noqa: E402
from lib.io_utils import write_jsonl, write_manifest  # noqa: E402


def channel_name(raw, fallback):
    if isinstance(raw, dict) and "channel" in raw:  # DiscordChatExporter shape
        return raw["channel"].get("name", fallback)
    return fallback


def iter_messages(raw):
    if isinstance(raw, dict) and "messages" in raw:  # DiscordChatExporter
        return raw["messages"]
    return raw  # our fallback exporter: a plain list


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=os.path.join(os.path.dirname(__file__), "..", "..", "raw", "discord"))
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "..", "normalized"))
    ap.add_argument("--meta", default=os.path.join(os.path.dirname(__file__), "..", "..", "meta"))
    ap.add_argument("--roster", default=None)
    ap.add_argument("--channel-map", default=os.path.join(os.path.dirname(__file__), "..", "..", "meta", "channel_map.json"),
                    help="JSON mapping channel_id -> {name, section, scope}")
    ap.add_argument("--authors", choices=["hash", "redact", "keep"], default="hash")
    args = ap.parse_args()
    name_pat = build_name_pattern(load_roster(args.roster)) if args.roster else None
    cmap = {}
    if args.channel_map and os.path.exists(args.channel_map):
        with open(args.channel_map, encoding="utf-8") as fh:
            cmap = json.load(fh)

    recs = []
    for path in sorted(glob.glob(os.path.join(args.raw, "*.json"))):
        if os.path.basename(path) in ("channels.json",):
            continue
        with open(path, encoding="utf-8") as fh:
            raw = json.load(fh)
        file_cid = os.path.splitext(os.path.basename(path))[0]
        cname = channel_name(raw, file_cid)
        for m in iter_messages(raw):
            author = (m.get("author") or {}).get("username") or (m.get("author") or {}).get("name") or ""
            cid = str(m.get("channel_id", "")) or file_cid
            cinfo = cmap.get(cid, {})
            recs.append({
                "message_id": str(m.get("id", "")),
                "platform": "discord",
                "channel": cinfo.get("name", cname),
                "channel_id": cid,
                "section": cinfo.get("section", "Unmapped"),
                "scope": cinfo.get("scope", "include"),
                "thread": None,
                "created_at": m.get("timestamp", ""),
                "edited_at": m.get("edited_timestamp") or m.get("timestampEdited"),
                "author_ref": author_ref(author, args.authors),
                "content": redact_text(m.get("content", ""), name_pat),
                "reply_to": str((m.get("referenced_message") or {}).get("id", "")) or None,
                "reactions": len(m.get("reactions", []) or []) or None,
                "has_attachments": bool(m.get("attachments")),
            })
    out = os.path.join(args.out, "chat_messages.jsonl")
    n = write_jsonl(out, recs)
    write_manifest(os.path.join(args.meta, "manifest_chat.json"), [out])
    print(f"Wrote {n} messages -> {out}")


if __name__ == "__main__":
    main()
