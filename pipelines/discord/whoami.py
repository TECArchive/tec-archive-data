#!/usr/bin/env python3
"""Diagnostic: identify the bot and list the guilds it is actually in.

Usage:
  DISCORD_BOT_TOKEN=... python3 pipelines/discord/whoami.py
"""
import json, os, sys, urllib.request, urllib.error

API = "https://discord.com/api/v10"

def get(path, token):
    req = urllib.request.Request(API + path, headers={
        "Authorization": f"Bot {token}",
        "User-Agent": "tec-archive-diag/1.0",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"HTTP {e.code} on {path}: {body}", file=sys.stderr)
        return None

def main():
    token = os.environ.get("DISCORD_BOT_TOKEN")
    if not token:
        print("Set DISCORD_BOT_TOKEN first.", file=sys.stderr); sys.exit(2)

    me = get("/users/@me", token)
    if me:
        print(f"BOT IDENTITY: username='{me.get('username')}'  id={me.get('id')}")
        print(f"  -> the managed ROLE in the server is named '{me.get('username')}'")

    guilds = get("/users/@me/guilds", token)
    if guilds is not None:
        print(f"\nBOT IS IN {len(guilds)} GUILD(S):")
        for g in guilds:
            print(f"  - {g.get('name')}  (id={g.get('id')})")
        target = "810180621930070088"
        in_target = any(g.get("id") == target for g in guilds)
        print(f"\nIn TEC guild {target}? {'YES' if in_target else 'NO'}")

if __name__ == "__main__":
    main()
