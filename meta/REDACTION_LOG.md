# Redaction Log

*Generated: 2026-06-30 (roster cleaned of common-word false positives)*

Personal names and usernames replaced with `[REDACTED]` (whole-word, case-insensitive), including heading anchors, across the six UNSCRUB documents.

## Method

1. Names parsed from meeting/onboarding headings.
2. Human review of recurring capitalized terms.
3. spaCy NER sweep for rare names (human-approved).
4. Common-word false positives (Data, Guide, Resources, Many, Crypto, Gathering, Recorder, Bear, Bell, Dare) removed from the roster.

## Coverage note

Full-text NER for five files; ~66%% stride-sampled for the 11.8MB Gravity Call notes (see KNOWN_GAPS).

## Totals

- Roster size: **135**
- Total replacements: **3865**

## Per-file

- Gravity Call notes (redacted).md: 926
- Hatcher Outreach Notes from Onbarding. (redacted).md: 786
- TEC Community Stewards Weekly Agenda (redacted).md: 1,139
- TEC Params Tues & Sunday Syncs - Agenda (redacted).md: 51
- TEC Transparency WG Agenda and Notes (redacted).md: 204
- ☎ TEC Call Agenda & Notes (redacted).md: 759

## Per-term counts

- `juan`: 264
- `livia`: 224
- `griff`: 207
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
- `paulo`: 23
- `gideon`: 22
- `suga`: 21
- `livi`: 20
- `vitor`: 20
- `mateo`: 19
- `rx`: 19
- `jeff`: 19
- `metaverde`: 18
- `dan`: 18
- `katy`: 18
- `gabi`: 16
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
- `shahinmridha`: 1
- `daud`: 1
- `auryn`: 1
- `mcmillan`: 1

---

## Published primary documents (Gap 4)

The 13 name-bearing source documents published to the public site's **Documents** section
(forum timeline, Code of Conduct, Community Covenant, working-group manifestos, retirement
records, process guidelines) were redacted with the same method: roster names + `@handles`
+ emails → `[REDACTED]`, then a spaCy NER audit of the originals. The audit surfaced six
real names the roster had missed — **Loie, Alzuru, Foster, Gonzalez, Anderson, Rex** — which
were added and re-redacted (verified zero remaining). The detailed forum timeline required
only a single redaction; its other proper-noun mentions are projects/protocols (Allo,
Balancer, Octant, etc.) and Conviction-Voting parameters ("Max Ratio"), not people.
