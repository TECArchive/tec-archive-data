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

### Onchain (Optimism) — explorer source
- **Source:** Optimism contracts (TEC token, redemption)
- **What is missing:** nothing structural — a sourcing constraint.
- **Why:** Etherscan's *free* API tier does not cover Optimism (chainid 10) and returns "Free API access is not supported for this chain." Gnosis (chainid 100) is covered.
- **Mitigation:** The exporter pulls Optimism from **Blockscout** (`optimism.blockscout.com`, free, no key). Captured: **8,273 TEC token transfers** (the full holder + redemption movement; token confirmed at 724 holders, matching the redemption snapshot). Not captured: contract **event logs** — Blockscout's legacy `getLogs` endpoint returns HTTP 500 and is unreliable. This is acceptable because the token transfers already record the economic substance of the sunset (claims, distributions). If event-level logs are later required, use Blockscout's REST v2 (`/api/v2/addresses/{addr}/logs`) or a paid/RPC source. The `TECClaim` deployment (`0x873f…`) is genuinely empty; the operative redemption contract is the dApp address (`0x5545…`).
