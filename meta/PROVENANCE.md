# Provenance

Records how data was collected, which credentials/permissions were used, and how
integrity is preserved. Fill in the export-run rows as each source is captured.

## Source systems & methods

| Source | Method / tool | Endpoint(s) | Credentials | Status |
| --- | --- | --- | --- | --- |
| Discourse forum | `pipelines/discourse/export_discourse.py` | `forum.tecommons.org` public read API (`/latest.json`, `/t/{id}.json`, `/t/{id}/posts.json`) | none (public); optional read API key for higher limits | exported (505 topics, 2,627 posts; normalized) |
| Onchain (Gnosis, chainid 100) | `pipelines/onchain/export_onchain.py` | Etherscan V2 API (`tokentx`, `getLogs`) | `ETHERSCAN_API_KEY` (free) | exported (20,368 transfers, 20,673 token logs) |
| Onchain (Optimism) | `pipelines/onchain/export_onchain.py` | Blockscout API (`tokentx`) — Etherscan free tier excludes Optimism | none (Blockscout is free) | exported (8,273 token transfers; event logs N/A via Blockscout legacy `getLogs`) |
| Discord | DiscordChatExporter or `pipelines/discord/export_discord.py` | Discord REST API v10 | `DISCORD_BOT_TOKEN` (bot in guild, Read Message History) | not yet run |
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
