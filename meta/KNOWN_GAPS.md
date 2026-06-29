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
