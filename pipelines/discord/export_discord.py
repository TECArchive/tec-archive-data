#!/usr/bin/env python3
"""
Export message history from TEC Discord channels into raw/discord/.

Discord has no public read API: this REQUIRES a bot token whose bot is a member of
the TEC guild with the "Read Message History" permission on the channels to export.
Private/role-gated channels and DMs are OUT OF SCOPE by archive policy.

Recommended alternative: DiscordChatExporter (https://github.com/Tyrrrz/DiscordChatExporter)
  dotnet DiscordChatExporter.Cli export -t <TOKEN> -c <CHANNEL_ID> -f Json -o raw/discord/

This script is a minimal pure-Python fallback using the Discord REST API.

Usage:
  DISCORD_BOT_TOKEN=... python export_discord.py --guild-id <ID> --out ../../raw/discord \\
      [--channels <id> <id> ...]   # omit to export all readable text channels
"""
from __future__ import annotations
import argparse
import json
import os
import sys
import time
import urllib.request
import urllib.error

API = "https://discord.com/api/v10"


def api_get(path: str, token: str, attempt: int = 0):
    req = urllib.request.Request(API + path, headers={
        "Authorization": f"Bot {token}",
        "User-Agent": "tec-archive (https://tecommons.org, 1.0)",
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 429 and attempt < 8:
            retry = 5.0
            try:
                retry = float(json.loads(e.read().decode()).get("retry_after", 5))
            except Exception:
                pass
            time.sleep(retry + 0.5)
            return api_get(path, token, attempt + 1)
        raise


def list_text_channels(guild_id: str, token: str):
    chans = api_get(f"/guilds/{guild_id}/channels", token)
    # types 0 = GUILD_TEXT, 5 = ANNOUNCEMENT
    return [c for c in chans if c.get("type") in (0, 5)]


def export_channel(channel_id: str, token: str, out_dir: str, sleep: float):
    messages, before = [], None
    while True:
        path = f"/channels/{channel_id}/messages?limit=100" + (f"&before={before}" if before else "")
        batch = api_get(path, token)
        if not batch:
            break
        messages.extend(batch)
        before = batch[-1]["id"]
        time.sleep(sleep)
        if len(batch) < 100:
            break
    with open(os.path.join(out_dir, f"{channel_id}.json"), "w", encoding="utf-8") as fh:
        json.dump(messages, fh, ensure_ascii=False)
    return len(messages)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--guild-id", required=True)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "..", "raw", "discord"))
    ap.add_argument("--channels", nargs="*", default=None)
    ap.add_argument("--sleep", type=float, default=0.6)
    args = ap.parse_args()
    token = os.environ.get("DISCORD_BOT_TOKEN")
    if not token:
        print("Set DISCORD_BOT_TOKEN (bot must be in the guild with Read Message History).", file=sys.stderr)
        sys.exit(2)
    os.makedirs(args.out, exist_ok=True)

    channels = args.channels
    if not channels:
        chans = list_text_channels(args.guild_id, token)
        channels = [c["id"] for c in chans]
        with open(os.path.join(args.out, "channels.json"), "w", encoding="utf-8") as fh:
            json.dump(chans, fh, indent=2)
        print(f"Discovered {len(channels)} text channels.")
    for cid in channels:
        try:
            n = export_channel(cid, token, args.out, args.sleep)
            print(f"  channel {cid}: {n} messages")
        except Exception as e:
            print(f"  channel {cid} failed: {e}", file=sys.stderr)
    print("Done. Raw Discord data in", args.out)


if __name__ == "__main__":
    main()
