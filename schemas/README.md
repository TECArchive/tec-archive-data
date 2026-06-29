# Schemas

JSON Schemas (draft 2020-12) for the **normalized**, de-identified datasets in `/normalized/`.
Raw exports in `/raw/` are source-native and are not constrained by these schemas.

## Datasets

| Dataset (normalized) | Schema | Source |
| --- | --- | --- |
| `forum_topics.jsonl` | `forum_topic.schema.json` | Discourse (forum.tecommons.org) |
| `forum_posts.jsonl` | `forum_post.schema.json` | Discourse |
| `chat_messages.jsonl` | `chat_message.schema.json` | Discord, Telegram |
| `onchain_transfers.jsonl` | `onchain_transfer.schema.json` | Gnosis + Optimism explorers |
| `onchain_events.jsonl` | `onchain_event.schema.json` | Gnosis + Optimism explorers |

All normalized datasets are newline-delimited JSON (JSONL), one record per line, UTF-8.

## De-identification

- `author_ref` is a **stable salted hash** of the original author handle (so the same person maps to the same token across records) **or** the literal `[REDACTED]`, depending on the pipeline `--authors` mode. The salt is secret and not committed, making the pseudonymization irreversible.
- Free-text `content` fields have personal names (per the redaction roster), emails, and phone numbers removed. See `pipelines/lib/redact.py` and `meta/REDACTION_LOG.md`.

## Epochs

For analysis, records can be bucketed into TEC's institutional epochs (see the public archive Timeline):

1. **Formation & Hatch design** — 2020-10 → 2021-12
2. **Commons Upgrade & live economy** — 2022-01 → 2022-12
3. **Strategic pivot & Optimism migration** — 2023
4. **Post-migration operations** — 2024
5. **Sunset** — 2025-01 → 2026-06 (redemption window close)

## Limitations

- Discord/Telegram coverage depends on access at export time; private channels and DMs are excluded by policy.
- Onchain decoding is best-effort and depends on supplied ABIs; raw topics/data are always retained.
- See `meta/KNOWN_GAPS.md` for specific coverage gaps.
