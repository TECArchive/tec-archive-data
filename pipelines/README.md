# Pipelines

Scripts to **export** (source-native → `/raw/`), then **normalize + de-identify**
(`/raw/` → `/normalized/`) each TEC data source. Core scripts use only the Python
standard library, so they run without installing anything.

```
pipelines/
  lib/         redact.py (names/PII + pseudonymization), io_utils.py (jsonl, checksums)
  discourse/   export_discourse.py  -> normalize_discourse.py
  discord/     export_discord.py    -> normalize_discord.py   (+ README: tokens/limits)
  onchain/     export_onchain.py    (Gnosis + Optimism explorers)
  requirements.txt
```

## Order of operations

1. **Export** raw data into `/raw/<source>/` (immutable once frozen).
2. **Freeze + checksum** the raw exports (back up in ≥2 locations) — Publication Checklist gate A.
3. **Normalize + redact** into `/normalized/*.jsonl` against `schemas/`.
4. **Validate** with `jsonschema` and record checksums in `meta/manifest_*.json`.

## Quick start

```bash
# 1) Discourse (public, no credentials needed)
python discourse/export_discourse.py --base-url https://forum.tecommons.org --sleep 1.0
TEC_PSEUDONYM_SALT=$(openssl rand -hex 16) \
  python discourse/normalize_discourse.py --roster ../meta/redaction_roster.txt --authors hash

# 2) Onchain (Gnosis via Etherscan key; Optimism via Blockscout, no key)
ETHERSCAN_API_KEY=xxx python onchain/export_onchain.py
python onchain/normalize_onchain.py   # raw -> onchain_transfers.jsonl + onchain_events.jsonl

# 3) Discord (bot token; bot must be in the guild — see discord/README.md)
DISCORD_BOT_TOKEN=xxx python discord/export_discord.py --guild-id <GUILD_ID>
TEC_PSEUDONYM_SALT=$SALT python discord/normalize_discord.py --roster ../meta/redaction_roster.txt
```

## Priority (per the Publication Checklist)

- **Priority 1:** Discourse (the governance record) and Onchain (independently verifiable). Both are obtainable now without private credentials.
- **Priority 2:** Discord (coordination history) — needs a guild bot token.
- **Priority 3:** Telegram — lowest governance value; same `chat_message` schema applies.

## Privacy

- `redact.py` strips roster names, emails, and phone numbers from message text.
- Author handles are pseudonymized with a **secret salt** (`TEC_PSEUDONYM_SALT`) — keep it out of the repo so pseudonyms are irreversible.
- Private channels and DMs are excluded by policy. See `../meta/REDACTION_LOG.md` and the public archive's Archival Policy.
