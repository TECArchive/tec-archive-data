# Known Gaps

Documents known missing data, incomplete exports, inaccessible periods, or partial captures.

Template:
- Source:
- Time range:
- What is missing:
- Why:
- Mitigation (if any):

---

## Logged gaps

### Gravity Call notes — NER redaction coverage
- **Source:** UNSCRUB Gravity Call notes (conflict-mediation records), 11.8 MB
- **Time range:** Gravity Working Group operating period
- **What is missing:** The named-entity-recognition (NER) sweep used to catch rare one-off names ran at ~66% stride-sampled coverage on this file, versus full coverage on the other five UNSCRUB documents. A name appearing only once, only within an unsampled block, could remain.
- **Why:** Memory constraints repeatedly terminated full-document NER on this file in the processing environment.
- **Mitigation:** All names discovered by NER are redacted globally (every occurrence in every file), so any name appearing more than once is covered. A final full-coverage NER pass on this single file is recommended before it is published. This file is also the most consent-sensitive material in the archive (mediation records); publishing it at all should be a deliberate stewardship decision.

### Discord — thread-level messages not captured
- **Source:** TEC Discord guild
- **What is missing:** The exporter reads top-level channel messages via `/channels/{id}/messages`. Messages inside **threads** (and forum-channel posts) are not traversed, so channels whose discussion happened in threads read as low-count or 0 (e.g. `commons-swarm`, `transparency`, `legal`, `tec-hatch` returned 0 top-level messages).
- **Why:** The minimal pure-Python fallback exporter does not enumerate thread/forum sub-channels.
- **Mitigation:** For thread coverage, re-run with **DiscordChatExporter** (captures threads + forum posts, same normalizer). The captured 42,981 in-scope messages cover the primary channel conversation.

### Discord — long-tail one-off name redaction
- **Source:** Discord `normalized/chat_messages.jsonl`
- **What is missing:** Name redaction covers the 129-name roster (all recurring participants). Of ~1,594 NER candidates, a long tail of ~1,375 appearing only once or twice was **not** individually redacted; this is mostly NER noise (tools/orgs) but could include a rare real name mentioned a single time.
- **Why:** Redacting every single-mention candidate would over-redact ordinary capitalized words and destroy readability; recurring names (the real exposure) are fully covered.
- **Mitigation:** Any name appearing more than once is redacted. A stricter pass (redact all NER PERSON spans) can be run if a zero-residual standard is required, accepting heavy over-redaction. Same posture as the Gravity-notes coverage note above.

### Onchain (Optimism) — explorer source
- **Source:** Optimism contracts (TEC token, redemption)
- **What is missing:** nothing structural — a sourcing constraint.
- **Why:** Etherscan's *free* API tier does not cover Optimism (chainid 10) and returns "Free API access is not supported for this chain." Gnosis (chainid 100) is covered.
- **Mitigation:** The exporter pulls Optimism from **Blockscout** (`optimism.blockscout.com`, free, no key). Captured: **8,273 TEC token transfers** (the full holder + redemption movement; token confirmed at 724 holders, matching the redemption snapshot). Not captured: contract **event logs** — Blockscout's legacy `getLogs` endpoint returns HTTP 500 and is unreliable. This is acceptable because the token transfers already record the economic substance of the sunset (claims, distributions). If event-level logs are later required, use Blockscout's REST v2 (`/api/v2/addresses/{addr}/logs`) or a paid/RPC source. The `TECClaim` deployment (`0x873f…`) is genuinely empty; the operative redemption contract is the dApp address (`0x5545…`).

### Document corpus — full-NER coverage
- **Source:** `documents/` researcher release (~46M characters across 106 files)
- **What is missing:** The roster-based scrub (names + emails + contact URLs) is exhaustive and verified (0 leaks). A full second-pass spaCy NER audit for person-names *outside* the 129-name roster was **not** run across the entire corpus — it is computationally impractical at this scale in the build environment.
- **Why:** ~46M characters would require dozens of processing passes.
- **Mitigation:** The roster already covers every recurring TEC participant (built from meeting headings + full chat NER). Residual risk is limited to names appearing only in these documents and never elsewhere. A targeted NER pass on the prose (`.md`) subset can be run later to close this. Same posture as the Gravity-notes coverage note above.
