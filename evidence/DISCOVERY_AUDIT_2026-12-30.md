# Biological Foundation Models discovery audit — 2026-12-30

## Local candidate and result

This is an unpublished **2.6.0 draft local candidate** derived from commit `aabab9988ddb7016de2c2ce5e5ca992ff1401999` (the published `v2.5.1` release; full baseline SHA recorded in `resource_metadata.json` and `evidence/refresh-2026-12-30/reviewed_changes.json`). `release_ref` remains `null`. No push, release, tag, deployment, or remote write was performed.

- Baseline (`2.5.1`, evidence review `2026-12-04`, reader/link release `2026-12-20`): **601** displayed records (`227` verified, `374` verified with limits; `159` non-commercial), **110** under review.
- Added: **22** displayed records (9 from Lane A sequence/omics/molecule; 13 from Lane B structure/spatial/multimodal/platform/benchmark after cross-lane deduplication of `bfm-pi-ultraprot` into a single `protein` record).
- Promoted from the under-review register: **1** (`bfm-haiku`, preserving its reserved stable ID after `zhihuanglab/Haiku` release v1.0.0 on 2026-12-25 added a root Penn Academic Software License Agreement `LICENSE` and README licence section, satisfying its recorded `reconsider_when` condition).
- Removed from the displayed catalog: **0** (`bfm-scchat` was confirmed as an exact cross-catalogue duplicate of `asa-scchat` with no licence file and no pretrained FM weights; its status and `audit_note` were updated while preserving its stable ID pending curator sign-off because this repository has no `deprecated_ids.json` tombstone mechanism).
- Re-reviewed held records: all **110** baseline entries (1 promoted, **29** deep-live-verified kept HOLDs with refreshed evidence, 80 automated-probe kept HOLDs).
- Placed on the under-review register: **28** deduplicated new candidates (19 from Lane A, 9 from Lane B after merging `bfm-fishi-c` into `dna` and matching `hEVO` to existing `bfm-hevo`).
- Updated existing displayed records: **55** total (**54** adjudicated updates — 12 fully re-verified to `2026-12-30` and 42 narrow link, redirect, or version updates strictly preserving prior `verified` dates — plus `bfm-scchat`, re-verified `2026-12-30`).
- Current draft candidate catalog: **624** displayed records (`226` verified, `398` verified with limits; `172` non-commercial), **137** under review (0 active/held ID overlap).

| Modality | Baseline (2.5.1) | Added | Promoted | Candidate (2.6.0) | New additions / promotions this cycle |
|---|---:|---:|---:|---:|---|
| DNA (`dna`) | 81 | 3 | 0 | 84 | AlphaGenome 2 (`bfm-alphagenome-2`), HViLM (`bfm-hvilm`), NucEngram (`bfm-nucengram`) |
| RNA (`rna`) | 57 | 1 | 0 | 58 | RiboLoop (`bfm-riboloop`) |
| Protein (`protein`) | 103 | 2 | 0 | 105 | ProteinJEPA (`bfm-proteinjepa`), π-UltraProt (`bfm-pi-ultraprot`) |
| Structure / Complex (`complex`) | 37 | 4 | 0 | 41 | ComplexMPNN (`bfm-complexmpnn`), HyDeNovo-1.0 (`bfm-hydenovo-1-0`), LQ-Molecule (`bfm-lq-molecule`), SimpleFold2 (`bfm-simplefold2`) |
| Small molecule (`molecule`) | 73 | 3 | 0 | 76 | GraniteChem (`bfm-granitechem`), HyFF (`bfm-hyff`), MolGPF (`bfm-molgpf`) |
| Single-cell (`singlecell`) | 60 | 0 | 0 | 60 | *(retained updates and new holds only)* |
| Spatial / Pathology (`spatial`) | 73 | 4 | 1 | 78 | MOOZY (`bfm-moozy`), Pathryoshka (`bfm-pathryoshka`), PixCell (`bfm-pixcell`), SpaFoundation (`bfm-spafoundation`); **promoted:** Haiku (`bfm-haiku`) |
| Multimodal (`multimodal`) | 33 | 0 | 0 | 33 | *(retained updates and new holds only)* |
| Platform / Hub (`platform`) | 31 | 2 | 0 | 33 | Heimdall (`bfm-heimdall`), RNA Zoo (`bfm-rna-zoo`) |
| Benchmark / Dataset (`benchmark`) | 53 | 3 | 0 | 56 | MisLocus (`bfm-mislocus`), PaCE (`bfm-pace`), Sepia (`bfm-sepia`) |
| **Total** | **601** | **22** | **1** | **624** | **22 added + 1 promoted** |

All 22 new additions and 1 promoted record carry `verified: 2026-12-30` and `audit_state: verified_with_limits`; 13 of the 23 carry `noncommercial: true` (including `bfm-haiku`). Among the 55 updated retained records, 13 fully re-verified records carry `verified: 2026-12-30`, while 42 narrow link, redirect, or partial version updates carry `date_modified: 2026-12-30` and preserve their prior `verified` dates.

## Method

Two disjoint Wave 1 discovery and verification lanes ran against the normalized identity baseline of 601 displayed records, 110 held records, and cross-catalogue indices (`reports/cross_catalogue_index.json`), covering the 2026-12-04 to 2026-12-30 window plus high-impact late-2025/2026 catalog gaps:

- **Lane A (`fm-evidence-seq`):** DNA, RNA, protein, molecule, and single-cell modalities (374 baseline displayed records). Proposed 9 additions, 19 new holds (plus 1 existing hold match `bfm-hevo`), 13 rejections, 10 substantive retained updates (9 re-verified `2026-12-30`, 1 narrow DOI update preserving `2026-07-13`), and 26 link-hygiene updates preserving prior `verified` dates.
- **Lane B (`fm-evidence-img`):** Complex, spatial/pathology, multimodal, platform, and benchmark modalities (227 baseline displayed records) plus the full 110-entry HOLD register audit. Proposed 14 additions (13 retained after cross-lane deduplication of `bfm-pi-ultraprot`), 1 promotion (`bfm-haiku`), 29 deep-live-verified kept holds with refreshed evidence, 10 new holds (9 retained after cross-lane deduplication of `bfm-fishi-c`), 12 rejections, 18 retained updates (3 re-verified `2026-12-30`, 15 preserving prior `verified` dates), and 1 curator-flagged cross-catalogue duplicate (`bfm-scchat`).

Every proposed addition, promotion, retained update, hold, and vocabulary/reader fix passed independent adversarial cross-catalogue adjudication (`reports/adversarial_review.json`), resolving cross-lane overlaps before editing:

- **`bfm-pi-ultraprot` (`CONF-02`):** Merged into a single `protein` record (matching the `bfm-instanovo-fm` MS/MS proteomics precedent), dropping Lane B's duplicate `multimodal` draft.
- **`bfm-fishi-c` (`CONF-05`):** Deduplicated to a single new `dna` HOLD (matching `bfm-hicfoundation` / `bfm-evo2hic`), dropping Lane B's `multimodal` duplicate.
- **`bfm-hevo` (`CONF-05`):** Matched to existing reserved HOLD `bfm-hevo` rather than creating a second entry; Lane A's 2026-12-30 live re-check of all three manually gated MulinLab Hugging Face repos is preserved in `hold_reviews.json`.
- **`bfm-scchat` vs `asa-scchat` (`CONF-06`):** Confirmed exact duplicate (unlicensed LLM scRNA-seq co-pilot, no pretrained FM weights); retained under `bfm-scchat` with updated status and `audit_note` pending curator sign-off on deletion/tombstone policy.
- **Normalized identity hygiene:** Redundant aliases normalizing identically to the primary name under `validate_catalog.py` (`UltraProt` on `bfm-pi-ultraprot`, `AlphaGenome-2` on `bfm-alphagenome-2`, `RNA-Zoo` on `bfm-rna-zoo`) were omitted while preserving all distinct aliases (`pi-UltraProt`, `UltraProt+`, `AlphaGenome v2`); spacing/hyphen variants still match in the interactive reader.

Machine-readable decisions and migration artifacts live under [`evidence/refresh-2026-12-30/`](refresh-2026-12-30/): [`candidate_decisions.json`](refresh-2026-12-30/candidate_decisions.json), [`hold_reviews.json`](refresh-2026-12-30/hold_reviews.json), [`reviewed_changes.json`](refresh-2026-12-30/reviewed_changes.json), [`link_recheck.json`](refresh-2026-12-30/link_recheck.json), and [`apply_2026_12_30_refresh.py`](refresh-2026-12-30/apply_2026_12_30_refresh.py).

## Held records

- **Promoted (1):** `bfm-haiku` (root Penn Academic Software License Agreement added in `zhihuanglab/Haiku` v1.0.0; weights remain manually gated on Hugging Face with `noncommercial: true`).
- **Kept on hold with refreshed deep-live evidence (29):** `bfm-florabert` (4th consecutive 404 on Drive weights — flagged for curator retirement watch), `bfm-protriever`, `bfm-scdiva`, `bfm-pearl`, `bfm-x-cell`, `bfm-alice` (GitHub restored 2026-12-05, blocker shifted to explicit upstream teacher-licence weight withholding), `bfm-neuralplexer3`, `bfm-molexar`, `bfm-vista-path`, `bfm-scdrugperturb-bench`, `bfm-eventhorizon`, `bfm-ofoldna`, `bfm-cagenmol-2`, `bfm-rnaseek`, `bfm-virtual-cell-challenge-2`, `bfm-carbon-x`, `bfm-vermeer`, `bfm-cellgemma`, `bfm-subcellpert`, `bfm-primo`, `bfm-bioreason-pro-2`, `bfm-ofantibody`, `bfm-zao`, `bfm-microclip`, `bfm-past`, `bfm-stamp`, `bfm-histodiffusion`, `bfm-epic` (challenge closes 2026-12-31), and `bfm-crisp`.
- **Kept on hold via automated primary-source probe (80):** No post-2026-12-04 release, licence addition, or paper update satisfying `reconsider_when` observed (`bfm-hevo` also confirmed unchanged by Lane A live check).
- **New on the register (28 deduplicated):** `bfm-ripple-perturbation`, `bfm-parnet-panrbpnet`, `bfm-proteinchat`, `bfm-nucleo`, `bfm-lark`, `bfm-pandora`, `bfm-devo`, `bfm-rnaprofile-q`, `bfm-bi-team`, `bfm-fishi-c`, `bfm-hyprot`, `bfm-fragbart`, `bfm-longconv-dna`, `bfm-single-domain-antibody-fm`, `bfm-looped-virtual-cell`, `bfm-metaalign`, `bfm-primol`, `bfm-achillesfm`, `bfm-salsa`, `bfm-microatlas`, `bfm-nanofold`, `bfm-pi-fold`, `bfm-pathmambavlm`, `bfm-pm1`, `bfm-pathocellbench`, `bfm-fusemap`, `bfm-atomlm-9b`, and `bfm-iterfold-v0-8`.

## Corrections to existing records

- **Fully re-verified updates (`verified: 2026-12-30`, 13 records):**
  - Peer-reviewed publications added: `bfm-aido-protein-16b` (Nature Methods as `ProteinMoE`, alias added), `bfm-pinal-denovo-pinal` (Nature), `bfm-ablang2-tcrlang` (Bioinformatics), `bfm-nafm` (Nature Machine Intelligence), `bfm-chemdfm` (Cell Reports Physical Science).
  - Major version, weight, and licence updates: `bfm-kermt` (v2.1.0 and `NV-KERMT-70M-v2-1`), `bfm-teddy` (Apache-2.0 safetensors checkpoints confirmed on Hugging Face), `bfm-opendde-preview` (renamed `OpenDDE (OpenDDE-v2 / Preview)`, preserving `OpenDDE Preview` alias; v2.0.0/v2.0.1 OpenDDE-v2 Community License; `audit_state` updated to `verified_with_limits`), `bfm-sam` (`micro-sam` v2.1.0, Hugging Face hosting, Nature Methods URL), `bfm-nvidia-bionemo-inference-runtime` (v0.3.0, canonical docs URL), `bfm-chatcell` (author preprint withdrawal notice and stale note cleanup), `bfm-holocell` (GPL-3.0 licence added; artifacts still pending), and curator-flagged `bfm-scchat` (unlicensed LLM co-pilot duplicate of `asa-scchat`).
- **Narrow link, redirect, and version updates preserving prior `verified` dates (42 records):**
  - Replaced flaky Europe PMC `fullTextXML` links with NCBI PMC HTML (`bfm-apicomplexan-gpn`, `bfm-chemical-dice-integrator`, `bfm-genna`, `bfm-ovo`, `bfm-grelu`) and paywalled Genome Research URL (`bfm-codonbert`).
  - Canonicalized moved GitHub repositories/orgs (`Biohub/esm-archive` on `bfm-esm-1b-esm-1v`, `bfm-esm-if1`, `bfm-esmfold`, `bfm-msa-transformer`; `microsoft/protein-frame-flow` on `bfm-frameflow`; `NVIDIA-BioNeMo/la-proteina` on `bfm-la-proteina`; `IBM-Labs/*` on `bfm-gp-molformer`, `bfm-molformer`, `bfm-mhg-ged`, `bfm-selfies-ted`, `bfm-smi-ssed-materials-smi-ssed`, `bfm-smi-ted-materials-smi-ted`), renamed Hugging Face repos (`bfm-ceno`, `bfm-xtrimopglm`), and domain/docs redirects (`bfm-pxdesign`, `bfm-boltzgen`, `bfm-boltzmol-1`, `bfm-boltzprot-1`, `bfm-omni-p3x`, `bfm-atacformer`, `bfm-molmim`, `bfm-alphagenome`, `bfm-openfold3`, `bfm-lambda`, `bfm-boltz-lab`, `bfm-gpt-rosalind`, `bfm-spora`, `bfm-helical`), and removed dead Polaris subpath on `bfm-runs-n-poses`.
  - Recorded narrow partial updates on `bfm-gem-chemrl-gem` (NMI DOI), `bfm-heist` (2026-12-20 rebuilt checkpoints), `bfm-esmfold2` (retrained confidence heads + Cutoff2025 variants), `bfm-k-fold` (v1.4.0), `bfm-omnigene-4` (2026-12-20 corrected BF16 merge), `bfm-proteindj` (v3.1.0 tag observed; v3.0.2 remains last fully audited release), and `bfm-bend-2-0` (arXiv v2).

## Reader, vocabulary, and licence updates

- **`index_reader.js`:** Replaced single-pass arrow splitting with `splitIO()` supporting ASCII and Unicode two-way arrows (`<->`, `↔`, `⇆`, `⇄`) alongside `->`, `→`, `=>` and semicolon-delimited multi-clause `io` strings left-to-right (preserving trailing output continuations such as `bfm-prostt5` without stranding `<` or shifting second-clause inputs into `output`).
- **`task_search.js`:** Aligned line 139 guard to `(?:models?|llms?) locally` for byte-parity across all three catalog readers.
- **`search_terms.json`:** Deduplicated repeated evidence tokens (`searching` in `retrieve.evidence`, `analyses` in `analysis.evidence`); preserved all 36 keys, canonical `http://edamontology.org/...` IRIs, CC BY-SA 4.0 credit, and zero record IDs.
- **`LICENSE-CONTENT.md`:** Added explicit CC BY-SA 4.0 carve-out for the adapted Research Tool Navigator / EDAM / EDAM Bioimaging search vocabulary (`search_terms.json` and embedded reader vocabulary).
- **`reader_links.json`:** Refreshed `bfm-proteindj` source notice (`checked: 2026-12-30`) and removed now-resolved redirect notices for `bfm-ceno` and `bfm-xtrimopglm`.
- **`MAINTENANCE.md`:** Preserved untouched (`Search_preview`'s newer `## Monthly reader search checks` kept; hash-drifted `Foundation_models.patch` intentionally not applied blindly).

## Coverage and uncovered scope

This refresh is a bounded discovery and verification sweep — **not a systematic literature review** and does not guarantee every December 2026 release was captured.

- **Lane A (sequence/omics/molecule):** 151 of 374 already-published clean-link retained records were not individually live-checked (prior `verified` dates preserved). Three arXiv-only retained records (`bfm-scontofm`, `bfm-ecenet`, `bfm-apcyc`) encountered arXiv API HTTP 429 rate-limiting. bioRxiv full texts returned HTTP 403 to scripted access (preprint metadata verified via bioRxiv API / Europe PMC / Crossref). Pure `cs.LG`/`cs.CL` papers outside `q-bio`/`chem-ph`/Hugging Face/Europe PMC/web queries were not exhaustively enumerated. `alphagenome.google/terms` is JS-rendered and unread by automated fetch.
- **Lane B (structure/spatial/multimodal/platform/benchmark + HOLD register):** Approximately 185 of 227 non-flagged retained records were not individually commit-checked due to GitHub `commits.atom` HTTP 429 rate-limiting (prior `verified` dates preserved). Three HOLD Zenodo API probes (`bfm-vir2vec`, `bfm-chemeleon-rxn`, `bfm-hifi-mol`) timed out. bioRxiv, OpenReview, and manually gated Hugging Face cards returned HTTP 403/401 to automated fetches. Historical `bio.rodeo` backlog entries remain unscreened.
- **No model execution:** No model checkpoints were downloaded, loaded, or executed; scientific benchmark claims and calibration properties are attributed to their cited sources.
- **Curator decisions deferred:** Stable-ID retirement/tombstone policy for `bfm-scchat` (exact duplicate of `asa-scchat`), retirement watch for `bfm-florabert` (4th consecutive 404), record-shape ruling for `bfm-bioreason-pro-2` vs `bfm-bioreason-pro`, and post-challenge 2026 data release watch for `bfm-virtual-cell-challenge-2` and `bfm-epic`.

## Local checks

- **Idempotent migration (`evidence/refresh-2026-12-30/apply_2026_12_30_refresh.py`):** Second run left `models_final.json`, `records_under_review.json`, `reader_links.json`, and `resource_metadata.json` byte-identical.
- **Deterministic build (`PYTHONDONTWRITEBYTECODE=1 python3 -B build.py`):** `DETERMINISM PASS: 17 generated artifacts are byte-stable`.
- **Preview validator (`validate_catalog.py`):** `PASS: 0 errors, 1 warning(s)` (only the expected draft `release_ref: null` warning).
- **Release validator (`validate_catalog.py --release`):** `FAILED: 1 error(s), 0 warning(s)` — fails **only** on `published release reference is unresolved (expected a human-created tag or release URL)`.
- **Maintenance gate (`maintenance/run_maintenance.py --mode quick`):** `MAINTENANCE PASS` (deterministic build, full Draft 2020-12 JSON Schema + FormatChecker + invariants, canonical data immutability, `git diff --check`).
- **Unit tests (`python3 -B -m unittest discover -s maintenance -p 'test_*.py'`):** **59/59 passed** (including new two-way arrow and multi-clause `splitIO` coverage in `maintenance/test_task_search.py`).
- **Live link verification (`evidence/refresh-2026-12-30/link_recheck.json` & updated `evidence/link_audit.tsv`):** 4,784 occurrences across 2,694 unique URLs (`0` missing, `0` stale, `0` unsafe rows in `link_audit.tsv`). All 193 newly added URLs plus 15 non-reachable URLs on modified records (208 total) were live-checked via `scripts/audit_links.py`: **191 reachable**, **17 restricted** (13 unauthenticated `api.github.com` 403 rate-limits — including 3 `IBM-Labs/materials` API URLs whose web repo answered HTTP 200 — and 4 known publisher bot-blocks on Wiley, RSC, PNAS, and Science), **0 missing (404/410)**, **0 http_error**, **0 network_error**.
- **Browser checks (Playwright Chromium `149.0.7827.55` on `docs/index.html`, offline `file:`):**
  - `node maintenance/check_task_search.cjs`: **PASS** (`bfm passed added, changed, removed, ID, keyword and offline checks`).
  - `node maintenance/check_reader.cjs chromium`: **PASS** (`actions` on desktop + 390×844 mobile, `identities`, `filters`, `examples`, `sorting`, `details`, `addresses`, `layouts`: `searches=1677`, `registerSearches=351`, `shortTitles=167`, `ambiguousTitles=14`, `filterCombinations=277`, `years=10`, `tasks=21`, `sortButtons=5`, `records=624`, `directLinks=624`, `registerLinks=137`, `layoutWidths=20`, `externalRequests=0`, `errors=0`).

Publication remains a separate step requiring explicit human approval.
