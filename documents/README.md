# TEC Archive — Document Release

This directory is a **cleaned, organized copy of the Token Engineering Commons' working documents**, prepared for researchers. Every file here has been de-identified (see *Redaction* below) and sorted so you can take exactly the slice you want — one working group, or the whole archive.

## How it's organized

```
documents/
  <Working Group or Area>/
    <Document type>/
      <document files>
```

Working groups/areas: Gravity WG, Community Stewards WG, Legal WG, Rewards WG, Tech Spec WG, Hatch Outreach WG, Transparency WG, Communitas WG, WG Omega (Research), Soft Gov, Communications & Commons Swarm, Economics & Params, Onboarding, and General & Foundational. Within each, documents are grouped by type (Manifestos, Agendas & notes, Audits, Proposals & specs, Policy & process, Retirement records, Spreadsheets & data, Presentations, Guides & reference).

**106 documents** are included (137 raw files collapsed by removing "Copy of…" duplicates and drafts).

## Downloads

Pre-built `.zip` bundles are in [`../bundles/`](../bundles). Download one working group, or everything:

| Bundle | Download |
| --- | --- |
| **Full archive (all documents)** | [tec-archive-documents-full.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/tec-archive-documents-full.zip) |
| Gravity WG | [Gravity-WG.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Gravity-WG.zip) |
| Community Stewards WG | [Community-Stewards-WG.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Community-Stewards-WG.zip) |
| Legal WG | [Legal-WG.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Legal-WG.zip) |
| Rewards WG | [Rewards-WG.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Rewards-WG.zip) |
| Tech Spec WG | [Tech-Spec-WG.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Tech-Spec-WG.zip) |
| Hatch Outreach WG | [Hatch-Outreach-WG.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Hatch-Outreach-WG.zip) |
| Transparency WG | [Transparency-WG.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Transparency-WG.zip) |
| Communitas WG | [Communitas-WG.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Communitas-WG.zip) |
| WG Omega (Research) | [WG-Omega-Research.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/WG-Omega-Research.zip) |
| Soft Gov | [Soft-Gov.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Soft-Gov.zip) |
| Communications & Commons Swarm | [Communications-Commons-Swarm.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Communications-Commons-Swarm.zip) |
| Economics & Params | [Economics-Params.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Economics-Params.zip) |
| Onboarding | [Onboarding.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/Onboarding.zip) |
| General & Foundational | [General-Foundational.zip](https://github.com/TECArchive/tec-archive-data/raw/main/bundles/General-Foundational.zip) |

## Redaction

Every document (`.md`, `.xlsx`, `.pptx`) was processed by `pipelines/docs/build_release.py`, which replaces personal names (a private roster), email addresses, and personal contact/profile URLs with `[REDACTED]`. Wallet addresses are **not** redacted — they are public on-chain identifiers, per the [Archival Policy]. Verification of this release: **0 residual roster-name leaks and 0 emails** across all 106 files.

**Coverage limitation:** the document corpus is ~46 million characters. The roster-based scrub is exhaustive and verified, but a full second-pass named-entity-recognition (NER) sweep for names *outside* the roster was not run across the entire corpus. A name that appears only in these documents (and never in the meeting-heading roster or the chat data) could remain. See `meta/KNOWN_GAPS.md`.

## What is deliberately excluded

Seven source files were **withheld** as a stewardship/privacy decision, not merely redacted:

- **Gravity conflict-mediation records** — `Gravity Call notes`, `Gravity Mediation form`, `Gravity observation form`, and the `Mediator self-reflection` — these document interpersonal conflict and are sensitive beyond names.
- **Credential/signer material** — `Access Document` and `Laser Tag Multisig`.
- **One 68 MB spreadsheet** (`TEC Twitter Content Planning`) excluded for size; available on request.

Source provenance and method are recorded in `meta/PROVENANCE.md`, `meta/REDACTION_LOG.md`, and the machine-readable `meta/documents_manifest.json`.
