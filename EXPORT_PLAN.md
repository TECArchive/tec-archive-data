# Export Plan

The concrete plan for populating this repository with TEC's primary data, in priority
order. Pipelines and schemas are built; the remaining work is running them (some need
credentials) and freezing the results.

## Status at a glance

| Source | Priority | Pipeline ready | Exported | Normalized | Verified |
| --- | --- | --- | --- | --- | --- |
| Discourse (forum) | 1 | ✅ | ☐ | ☐ | ☐ |
| Onchain — Gnosis | 1 | ✅ | ☐ | ☐ | ☐ |
| Onchain — Optimism | 1 | ✅ | ☐ | ☐ | ☐ |
| Discord | 2 | ✅ | ☐ | ☐ | ☐ |
| Telegram | 3 | schema only | ☐ | ☐ | ☐ |

## Steps

1. **Discourse + Onchain first** — both are obtainable now (Discourse is public; onchain
   needs only free explorer API keys). These are the highest-value, most verifiable sources.
2. **Freeze raw exports** under `/raw/` and back up to ≥2 locations; record locations in
   `meta/PROVENANCE.md`.
3. **Normalize + redact** into `/normalized/*.jsonl` using the secret pseudonym salt and the
   redaction roster.
4. **Validate** each dataset against `schemas/` and write `meta/manifest_*.json` checksums.
5. **Discord** — obtain a guild bot token, export governance-relevant channels, normalize.
6. **Document gaps** in `meta/KNOWN_GAPS.md` as they are discovered.

## Credentials needed (to be provided by an operator)

- `ETHERSCAN_API_KEY` — free Etherscan key, used for **Gnosis** (chainid 100). Note: Etherscan's *free* tier does NOT cover Optimism, so the exporter pulls **Optimism from Blockscout** (free, no key). Create the Etherscan key at https://etherscan.io/myapikey.
- `DISCORD_BOT_TOKEN` — a bot in the TEC guild with Read Message History.
- `TEC_PSEUDONYM_SALT` — a random secret used for author pseudonymization (do not commit).
- (optional) `DISCOURSE_API_KEY` / `DISCOURSE_API_USERNAME` — only for higher rate limits.

See `pipelines/README.md` for exact commands.
