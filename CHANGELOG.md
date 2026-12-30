# Changelog

All notable public changes to this resource are documented here.

## 2.6.0 — 2026-12-30

- Added 22 verified models, platforms, and benchmarks across eight modalities (9 from the sequence/omics/molecule lane, 13 from the structure/spatial/multimodal/platform/benchmark lane after deduplicating `bfm-pi-ultraprot` into a single `protein` record) and promoted 1 previously held record (`bfm-haiku`, preserving its reserved ID after release v1.0.0 added the Penn Academic Software License Agreement), taking the displayed catalog from 601 to **624** records (`226` verified, `398` verified with limits).
- Re-reviewed all 110 held candidates (1 promoted, 29 deep-live-verified with refreshed evidence, 80 automated-probe kept) and placed 28 deduplicated new candidates on the under-review register (19 from Lane A, 9 from Lane B, deduplicating `bfm-fishi-c` into `dna` and matching `hEVO` to existing `bfm-hevo`), taking the separate register from 110 to **137** entries with zero active/held ID overlap.
- Updated 55 existing displayed records: 54 adjudicated updates (12 fully re-verified with `verified: 2026-12-30` — peer-reviewed journal versions for AIDO.Protein-16B/ProteinMoE, Pinal, AbLang2/TCRLang, NaFM, and ChemDFM; KERMT v2.1.0; TEDDY Apache-2.0 weights confirmation; OpenDDE v2.0.1 and OpenDDE-v2 Community License; μSAM v2.1.0; BioNeMo Inference Runtime v0.3.0; ChatCell preprint withdrawal notice; HoloCell GPL-3.0 licence note — plus 42 narrow link, redirect, or version updates strictly preserving their prior `verified` dates) and 1 curator-flagged cross-catalogue duplicate update (`bfm-scchat`, re-verified `2026-12-30` to disclose its unlicensed LLM co-pilot status and exact overlap with `asa-scchat` while preserving its stable ID pending human removal sign-off; 13 retained records re-verified to `2026-12-30` in total).
- Hardened the standalone reader and vocabulary: fixed `index_reader.js` I/O arrow splitting to handle two-way arrows (`<->`, `↔`, `⇆`, `⇄`) and multi-clause `;` descriptions left-to-right; aligned `task_search.js` plural `(?:models?|llms?) locally` guard across all three readers; deduplicated repeated evidence tokens (`searching`, `analyses`) in `search_terms.json`; added an explicit CC BY-SA 4.0 carve-out for the adapted EDAM/Navigator search vocabulary in `LICENSE-CONTENT.md`; and updated `reader_links.json` source notices (`bfm-proteindj` refreshed; resolved redirect notices removed for `bfm-ceno` and `bfm-xtrimopglm`).
- Recorded method, coverage limits, and every adjudicated decision in `evidence/DISCOVERY_AUDIT_2026-12-30.md` and `evidence/refresh-2026-12-30/`.

## 2.5.1 — 2026-12-20

- Corrected [three references](evidence/RELEASE_2026-12-20.md). ProteinDJ cites the version reviewed in December. ODesign retains the official project page while its server has a certificate error. OmniBioTE links to the same paper on PubMed Central. The other 598 records are unchanged.

- Updated the [interactive reader](evidence/2026-12-20-reader-preview.md) to separate published results, similar names and candidates under review. Added direct record links, edition notices, year filtering and links to matching collection entries.
- Replaced the inferred download filter with a narrow **Code + weights** label. Expanded rows show the original access statement, verification date, later edits and evidence sources. The update preserves membership, review decisions, verification dates and licence classifications.
- Added deterministic checks and an optional browser test suite for search, filters, source notices, direct links and mobile layouts.
- Added plain-text AI reading guide (`llms.txt`, synced to `docs/llms.txt` by `build.py` and linked from `README.md`, `docs/index.html`, and `docs/sitemap.xml`), a querying section in `README.md`, and read-only query signposts in `AGENTS.md`, `CLAUDE.md`, and `MAINTENANCE.md`. The reading guide itself changes no records or verification dates.

## 2.5.0 — 2026-12-04

- Added 55 models, platforms and benchmarks (42 from this cycle's discovery
  lanes, 13 from a second review of November's discovery leads) and promoted
  8 previously held records, taking the displayed catalog to 601. Every
  addition and promotion passed a separate review agent instructed to refute
  it. Some are established resources the index lacked (e.g. ANI, μSAM,
  ProteinWorkshop, DGEB, SELFIES-TED).
- Re-reviewed all 77 held records (7 promoted, 1 split, 2 retired) and all 93
  November leads; 110 candidates are now under review, each with a stated
  condition.
- Corrected 20 existing records: new versions (ESMFold2.1, K-Fold 1.2, Rosetta
  Foundry 1.0, UBio-MolFM V1.5, CodonFM-Encodon 5B), access and licence wording
  (Cell-DINO weights are non-commercial and request-gated; MGM2 code is now
  MIT; OMNI's remaining weights are CC BY-NC-ND 4.0 behind an access request),
  journal versions, and moved or broken links.
- Recorded method, coverage limits and every decision in
  `evidence/DISCOVERY_AUDIT_2026-12-04.md` and `evidence/refresh-2026-12-04/`.
- Set the immutable release reference after owner review and publication authorization.

## 2.4.0 — 2026-11-06

- Added 52 models, platforms and benchmarks (41 from this cycle's discovery
  lanes, 11 from a second review of October's discovery leads), taking the
  displayed catalog to 538. Every addition passed a separate review agent
  instructed to refute it. Some are established resources the index lacked
  (e.g. FLIP, PoseBusters, PLINDER, DNABERT-S, QuiltNet, CaLM).
- Re-reviewed all 37 held records (none met its condition) and all 91 October
  leads; 40 leads now sit on the under-review register with stated
  conditions, so 77 candidates are under review.
- Calibrated uncertainty: added the THUNDER and PRISM pathology benchmarks,
  which score calibration; stated ESMFold's per-residue confidence output.
- Corrected 18 existing records: journal versions of preprints, new family
  members (Scooby-2, AceFF-2-OMOL), access and licence wording (CodonBERT is
  now flagged non-commercial; Protenix v2 weights are proprietary), archived
  repositories, the Carbon technical-report link and ODesign's unreachable
  web server.
- Recorded method, coverage limits and every decision in
  `evidence/DISCOVERY_AUDIT_2026-11-06.md` and `evidence/refresh-2026-11-06/`.
- Set the immutable release reference after owner review and publication authorization.

## 2.3.0 — 2026-10-10

- Added 80 models, platforms and benchmarks across all ten categories, and
  promoted 7 previously held records whose conditions are now met, taking the
  displayed catalog to 486. Every addition and promotion passed a separate
  review agent instructed to refute it. Some additions are canonical older
  models the index lacked (e.g. GearNet, HIPT, CTransPath, AIMNet2, MACE-OFF).
- Re-reviewed all 44 held records: 7 promoted, 4 retired with documented
  reasons (xTrimoGene is now an alias of scFoundation), 33 kept with refreshed
  conditions. Moved Molexar to the register after its official code was
  withdrawn. 37 candidates remain under review.
- Opened a calibrated-uncertainty lane: added the MUBen benchmark and stated
  the confidence outputs of AlphaFold2, AlphaFold 3 and EVE where primary
  sources support it.
- Corrected 32 existing records for moved repositories and hub organisations,
  journal versions of preprints, access and licence wording, and archived
  upstream code. Fixed the UMA documentation link that had failed the weekly
  link audit since 2026-09-14.
- Added a separate `evidence_review_date` to the resource metadata.
- Recorded method, coverage limits and every decision in
  `evidence/DISCOVERY_AUDIT_2026-10-10.md` and `evidence/refresh-2026-10-10/`.
- Set the immutable release reference after owner review and publication authorization.

## 2.2.0 — 2026-09-11

- Added or promoted 11 models and benchmarks across RNA, DNA, protein,
  molecular and benchmark categories, taking the displayed catalog to 400.
  Re-reviewed all 39 previous HOLD conditions; 44 candidates remain held.
- Corrected GPN-MSA's publication and deprecation information and moved ALICE
  to a reversible HOLD after its official repository and model access failed.
  Preserved stable IDs, prior evidence and unchanged verification dates.
- Distinguished code, weights, datasets, gating and reuse terms, including
  RIBOSPAN's custom licence and separately licensed model archives.
- Enabled accurate dated evidence paths with file-existence validation,
  rebuilt all distributions deterministically and recorded the full source,
  link and independent review evidence for this refresh.

## 2.1.1 — 2026-08-14

- Added a visible version-and-date badge to the index header, generated from
  `resource_metadata.json`, so the most recent published update is legible at
  a glance and refreshes automatically with every release.
- No catalog records, evidence classifications, or data distributions changed.

## 2.1.0 — 2026-08-13

- Added 42 verified records across all ten modalities from a delegated discovery and verification refresh covering the mid-June to mid-August window plus older catalog gaps.
- Promoted ChemBERTa-3, the Virchow family, and the H-optimus family out of the under-review register after their recorded reconsideration conditions were met, encoding member-specific access and licence terms rather than one family-level flag.
- Re-reviewed every under-review candidate against primary sources, added ten new holds, refreshed fourteen hold reasons with materially new evidence, and grew the register to 39 entries.
- Removed the dead model-hub link from the scMulan record, completing the correction prescribed by the 2026-07-13 source audit.
- Made the link audit polite per host so burst-induced rate limiting cannot be misread as an availability finding, and fixed artifact upload in the continuous quality workflow.

No DOI is assigned to this release.

## 2.0.1 — 2026-07-14

- Increased the index's main reading text, explanatory details, and column headings for more comfortable use while preserving the compact research-table layout.
- Kept badges, filters, metadata, catalog records, and evidence classifications unchanged.

## 2.0.0 — 2026-07-14

- Refreshed the displayed foundation-model catalog through separate delegated review lanes with adversarial coordinator cross-checking.
- Moved unresolved or out-of-scope records to a non-displayed review register while preserving stable identifiers and decisions.
- Added schema-validated JSON, JSON-LD metadata, provenance, evidence dates, content and code licences, and release-level metadata.
- Added a reproducible agent-neutral maintenance protocol, deterministic builds, strict release validation, link auditing, and continuous quality checks.
- Redesigned the interactive index for clearer filtering, responsive use, and accessibility.

No DOI is assigned to this release.
