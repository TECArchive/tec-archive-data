# TEC Archive Data

This repository contains **sanitized, standardized data exports** for the Token Engineering Commons public archive.

## Goals

- Preserve TEC history across platforms (Discord, Discourse, Telegram, onchain)
- Provide **raw access** while **removing identities** and standardizing schemas
- Enable reproducible pipelines and verifiable provenance

## What this repo contains

- `datasets/` — exported datasets (prefer compressed JSONL or Parquet)
- `schemas/` — JSON Schemas + documentation
- `pipelines/` — scripts to fetch, sanitize, and standardize data
- `meta/` — dataset manifests, checksums, and provenance notes

## Privacy / Safety

This repo is intended to be **public** only if:
- user identifiers are removed or irreversibly pseudonymized
- private channels/DMs are excluded
- sensitive content is redacted (emails, phone numbers, addresses, secrets)

If you are publishing this publicly, treat this as a **data release** process.

## License

TBD (recommend CC-BY 4.0 for derived/curated datasets, but depends on source ToS).
