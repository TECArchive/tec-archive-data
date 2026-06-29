# Redaction Log

*Generated: 2026-06-29*

Records redactions applied to the UNSCRUB working documents before publication.

## Rule

- **Action:** personal names and usernames replaced with `[REDACTED]` (whole-word, case-insensitive), including heading-anchor slugs.
- **Rationale:** remove personal identities per the Archival Policy while preserving the documentary record.
- **Scope:** the six UNSCRUB source documents.

## Method

1. Names parsed from meeting/onboarding headings (high-confidence roster).
2. Human review of recurring capitalized terms (names kept, domain terms excluded).
3. Named-entity-recognition (spaCy `en_core_web_sm`) sweep over the redacted output to catch rare one-off names; results human-reviewed and approved.
4. Final deterministic replacement over the original documents.

## Coverage note

The NER sweep ran over full text for five files and at ~66%% stride-sampled coverage for the 11.8MB Gravity Call notes (memory constraints). A final full-coverage NER pass on that file is recommended before publication. See `KNOWN_GAPS.md`.

## Totals

- Roster size (terms redacted): **145**
- Total replacements: **4221**

## Per-file replacements

- Gravity Call notes (redacted).md: 1,082
- Hatcher Outreach Notes from Onbarding. (redacted).md: 810
- TEC Community Stewards Weekly Agenda (redacted).md: 1,197
- TEC Params Tues & Sunday Syncs - Agenda (redacted).md: 56
- TEC Transparency WG Agenda and Notes (redacted).md: 236
- ☎ TEC Call Agenda & Notes (redacted).md: 840

## Per-term replacement counts

- `juan`: 264
- `livia`: 224
- `griff`: 207
- `data`: 190
- `tamara`: 189
- `bianca`: 157
- `durgadas`: 143
- `eduardo`: 143
- `zep`: 132
- `ivy`: 132
- `nate`: 109
- `chuy`: 98
- `craig`: 96
- `jake`: 90
- `juanka`: 85
- `gus`: 76
- `nikola`: 76
- `tam`: 76
- `santi`: 66
- `jess`: 64
- `manu`: 61
- `zeptimus`: 58
- `mitch`: 55
- `ygg`: 55
- `zepti`: 52
- `sem`: 52
- `many`: 48
- `edu`: 46
- `sebnem`: 43
- `juank`: 42
- `angela`: 40
- `vy`: 38
- `angie`: 35
- `lauren`: 33
- `marko`: 33
- `jessicazartler`: 31
- `mert`: 30
- `jessica`: 29
- `crypto`: 25
- `guide`: 25
- `bear`: 24
- `paulo`: 23
- `gideon`: 22
- `suga`: 21
- `livi`: 20
- `vitor`: 20
- `mateo`: 19
- `rx`: 19
- `jeff`: 19
- `resources`: 18
- `metaverde`: 18
- `dan`: 18
- `katy`: 18
- `gabi`: 16
- `gathering`: 14
- `gene`: 14
- `enti`: 14
- `luuk`: 14
- `tonga`: 13
- `luke`: 13
- `jeremy`: 12
- `david`: 12
- `max`: 11
- `wesley`: 11
- `blairv`: 11
- `pat`: 11
- `acidlazzer`: 10
- `bends`: 10
- `vyvy`: 10
- `nuggan`: 10
- `fabio`: 10
- `carlos`: 9
- `dani`: 9
- `kris`: 9
- `felix`: 9
- `bell`: 8
- `santiago`: 8
- `federico`: 8
- `anna`: 7
- `simon`: 7
- `ruben`: 7
- `jakub`: 7
- `ludo`: 7
- `james`: 6
- `rex`: 6
- `aloysious`: 6
- `alex`: 6
- `shawn`: 6
- `nikoline`: 6
- `jose`: 6
- `kike`: 6
- `heater`: 6
- `gabriel`: 5
- `ddan`: 5
- `ryeder`: 5
- `solsista`: 5
- `blair`: 5
- `vega-patiño`: 5
- `jonas`: 5
- `amin`: 5
- `merlin`: 5
- `tannr`: 5
- `fabien`: 5
- `sponnet`: 5
- `sam`: 5
- `michelle`: 5
- `jerome`: 5
- `peter`: 4
- `tom`: 4
- `zargham`: 4
- `shermin`: 4
- `paula`: 4
- `contessa`: 3
- `kuhn`: 3
- `recorder`: 3
- `chris`: 3
- `catoya`: 3
- `kristofer`: 3
- `nico`: 3
- `luis`: 2
- `clara`: 2
- `miguelb`: 2
- `makkiyzy`: 2
- `gaian`: 2
- `paul`: 2
- `felipe`: 2
- `oxprivxcg`: 2
- `viñas`: 2
- `lisa`: 2
- `gondlr`: 1
- `jasontphelps`: 1
- `junka`: 1
- `lívia`: 1
- `boonjue`: 1
- `zach`: 1
- `stef`: 1
- `inna`: 1
- `dare`: 1
- `shahinmridha`: 1
- `daud`: 1
- `auryn`: 1
- `mcmillan`: 1
