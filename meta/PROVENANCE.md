# Provenance

Records how data was collected, which credentials/permissions were used, and how
integrity is preserved. Fill in the export-run rows as each source is captured.

## Source systems & methods

| Source | Method / tool | Endpoint(s) | Credentials | Status |
| --- | --- | --- | --- | --- |
| Discourse forum | `pipelines/discourse/export_discourse.py` | `forum.tecommons.org` public read API (`/latest.json`, `/t/{id}.json`, `/t/{id}/posts.json`) | none (public); optional read API key for higher limits | exported (505 topics, 2,627 posts; normalized) |
| Onchain (Gnosis, chainid 100) | `pipelines/onchain/export_onchain.py` | Etherscan V2 API (`tokentx`, `getLogs`) | `ETHERSCAN_API_KEY` (free) | exported (20,368 transfers, 20,673 token logs) |
| Onchain (Optimism) | `pipelines/onchain/export_onchain.py` | Blockscout API (`tokentx`) — Etherscan free tier excludes Optimism | none (Blockscout is free) | exported (8,273 token transfers; event logs N/A via Blockscout legacy `getLogs`) |
| Discord | `pipelines/discord/export_discord.py` | Discord REST API v10 (`/guilds/{id}/channels`, `/channels/{id}/messages`) | `DISCORD_BOT_TOKEN` (bot in guild; Administrator granted temporarily to read role-gated channels) | exported (75 channels; 89,409 msgs raw; **42,981 in-scope** after excluding bot/mod/empty noise; normalized, author-hashed, name-redacted) |
| Telegram | (same `chat_message` schema) | Telegram export | account access | not yet run |

Contract addresses used for the onchain export are recorded in `meta/ONCHAIN_ADDRESSES.md`.

## Export-run log

Record one row per export run when performed:

- Date (UTC):
- Source:
- Operator:
- Tool + version:
- Parameters (base URL, chains, channel ids, page caps):
- Output path(s) in `/raw/`:
- Record counts:
- Notes / errors (link to KNOWN_GAPS entries):

### 2026-07 — Discord export
- **Source:** Token Engineering Commons Discord guild `810180621930070088`
- **Tool:** `pipelines/discord/export_discord.py` (REST API v10, `Bot` token auth, per-channel `before`-pagination, 429 backoff)
- **Access:** Bot added via OAuth (`bot` scope, View Channels + Read Message History). The guild runs **Wick** anti-bot, which kicked the unverified bot on join; its owner-gated join-gate filters (`w!jg 6a/4a`) were temporarily relaxed to admit the bot. Role-gated channels initially returned 403; **Administrator** was granted to the bot's role to read them, then removed after the run.
- **Output:** `raw/discord/*.json` (one file per channel) + `raw/discord/channels.json`
- **Counts:** 75 text channels discovered; 89,409 messages captured across 39 non-empty channels.
- **Channel directory / allowlist:** `meta/channel_map.json` maps every channel id → name + section (Information, TEC Coordination, Archive, Archive2) + `scope`. Excluded as out-of-scope (`scope: exclude`): `bot-logs`, `tec-github-updates`, `bot-setup`, `testing`, `moderation`, `new member log`, `play music` → **42,981 messages in scope for publication.**
- **Normalization:** `run_normalize.sh` → author handles hashed (salted HMAC), emails/phones/mention-IDs/personal profile URLs stripped, participant names redacted from bodies (see REDACTION_LOG). Output `normalized/chat_messages.jsonl`.
- **Notes:** Raw exports contain real usernames and remain gitignored (`raw/`). Thread-level messages not captured — see KNOWN_GAPS.

## Integrity

- Raw exports are treated as **immutable** once frozen; do not edit by hand.
- Each normalized dataset has an accompanying `meta/manifest_*.json` with SHA-256
  checksums (written by `pipelines/lib/io_utils.write_manifest`).
- Freeze raw exports and back them up in **at least two locations** before publication
  (Publication Checklist gate A). Record those locations here.

## De-identification

- Names/PII redacted from free text via `pipelines/lib/redact.py` (same roster used for
  the UNSCRUB documents; see `meta/REDACTION_LOG.md`).
- Author handles pseudonymized with a secret salt (`TEC_PSEUDONYM_SALT`), not committed,
  making the mapping irreversible.
