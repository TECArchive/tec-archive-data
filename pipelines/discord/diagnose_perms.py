#!/usr/bin/env python3
"""Diagnose why the bot can't read certain channels.

Shows the bot's roles, whether it has Administrator, and computes its EFFECTIVE
permission on a specific channel (applying Discord's overwrite rules).

Usage:
  DISCORD_BOT_TOKEN=... python3 pipelines/discord/diagnose_perms.py \
      --guild-id 810180621930070088 --channel 810180622017757185
"""
import argparse, json, os, sys, urllib.request, urllib.error

API = "https://discord.com/api/v10"
VIEW = 1 << 10          # 1024  View Channel
READ_HIST = 1 << 16     # 65536 Read Message History
ADMIN = 1 << 3          # 8     Administrator

def get(path, token):
    req = urllib.request.Request(API + path, headers={
        "Authorization": f"Bot {token}", "User-Agent": "tec-diag/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} on {path}: {e.read().decode()[:200]}", file=sys.stderr)
        return None

def has(bits, flag): return (int(bits) & flag) == flag

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--guild-id", required=True)
    ap.add_argument("--channel", required=True)
    a = ap.parse_args()
    token = os.environ.get("DISCORD_BOT_TOKEN")
    if not token: print("Set DISCORD_BOT_TOKEN", file=sys.stderr); sys.exit(2)

    me = get("/users/@me", token)
    if not me: return
    bot_id = me["id"]
    print(f"Bot: {me['username']} ({bot_id})")

    guild = get(f"/guilds/{a.guild_id}", token)
    if not guild: return
    print(f"Guild owner_id: {guild['owner_id']}")
    roles = {r["id"]: r for r in guild["roles"]}
    everyone = roles[a.guild_id]  # @everyone role id == guild id

    member = get(f"/guilds/{a.guild_id}/members/{bot_id}", token)
    if not member:
        print("!! Bot is not a member of this guild (or can't be fetched).")
        return
    my_role_ids = member["roles"]
    print("\nBot's roles:")
    for rid in my_role_ids:
        r = roles.get(rid, {})
        print(f"  - {r.get('name','?')}  perms={r.get('permissions')}  admin={has(r.get('permissions',0), ADMIN)}")

    # base permissions
    base = int(everyone["permissions"])
    for rid in my_role_ids:
        base |= int(roles[rid]["permissions"])
    print(f"\nBase (server-wide) Administrator? {has(base, ADMIN)}")
    if has(base, ADMIN):
        print(">> Bot has Administrator server-wide. It should read ALL channels.")
        print(">> If it still 403s, something is STRIPPING admin (e.g. Wick anti-nuke) or the grant didn't save.")

    # channel overwrites
    ch = get(f"/channels/{a.channel}", token)
    if not ch: return
    print(f"\nChannel: {ch.get('name')}  type={ch.get('type')}")
    ows = {o["id"]: o for o in ch.get("permission_overwrites", [])}
    perm = base
    if not has(base, ADMIN):
        # @everyone overwrite
        eo = ows.get(a.guild_id)
        if eo: perm = (perm & ~int(eo["deny"])) | int(eo["allow"])
        # role overwrites (accumulate)
        allow = deny = 0
        for rid in my_role_ids:
            o = ows.get(rid)
            if o: allow |= int(o["allow"]); deny |= int(o["deny"])
        perm = (perm & ~deny) | allow
        # member overwrite
        mo = ows.get(bot_id)
        if mo: perm = (perm & ~int(mo["deny"])) | int(mo["allow"])
    print(f"  Effective View Channel:        {has(perm, VIEW)}")
    print(f"  Effective Read Message History:{has(perm, READ_HIST)}")
    print("\nThere is a per-channel/member overwrite for the BOT:" , bot_id in ows)
    if a.guild_id in ows:
        eo = ows[a.guild_id]
        print(f"@everyone overwrite on this channel: allow={eo['allow']} deny={eo['deny']}  (denies View={has(int(eo['deny']),VIEW)}, denies ReadHist={has(int(eo['deny']),READ_HIST)})")

if __name__ == "__main__":
    main()
