# Maintenance protocol

This is the canonical, agent-neutral operating guide for the Biological Foundation Models index. `CLAUDE.md`, `AGENTS.md`, and `.claude/skills/` are adapters to this file; if they disagree, this file wins. For read-only querying of this catalog (without editing the repository), see [`llms.txt`](llms.txt) or the querying section in [`README.md`](README.md).

## Purpose and boundary

The resource is a curated decision aid covering reusable biological foundation models plus clearly labelled platforms and benchmarks. A model must be pretrained, reusable, and broader than one task. Pathology and spatial imaging route to `spatial`; datasets/leaderboards to `benchmark`; serving/tooling hubs to `platform`.

The index is curated, not a paper feed. A new publication is not sufficient evidence for inclusion. Do not infer scientific superiority, clinical fitness, or legal reuse from presence in the catalog.

## Sources of truth

- `models_final.json`: canonical displayed records; the only release catalog data edited by hand or a reviewed migration.
- `records_under_review.json`: complete non-displayed HOLD candidates, with reserved IDs, reasons, evidence, and reconsideration conditions.
- `schema.json`: JSON Schema 2020-12 contract.
- `resource_metadata.json`: resource identity, dates, version, provenance, creator/publisher/licence decisions.
- `llms.txt`: plain-text reading guide for AI assistants and scripts (synced to `docs/llms.txt` by `build.py`).
- `build.py`: deterministic build and synchronization entry point.
- `validate_catalog.py`: preview/release validation.
- `evidence/`: dated discovery and link-audit evidence.
- `docs/` and the root HTML/Markdown/JSON-LD files: generated distributions; never hand-edit them.

Counts are derived from `models_final.json`; never hard-code a count in agent instructions.

## Record identity and dates

- Preserve every existing `id`, even after a rename. Add old names to `aliases`.
- New records receive a unique `bfm-*` ID, `date_added`, and an evidence-backed `verified` date.
- `verified` means the record's claims and cited sources were checked on that date. A rebuild is not verification and must never refresh it.
- Use `date_modified` only when a record materially changes.
- Do not reintroduce relative `new` flags.

## Update workflow

1. Read this file, `schema.json`, and the latest dated evidence note.
2. Build normalized current name and alias sets before discovery.
3. Choose mode:
   - Quick correction/addition: bounded known records, still fully verified.
   - Full refresh: independent discovery lanes covering all 10 modalities, followed by shuffled adversarial review.
4. Verify current primary sources: matching paper/DOI, official repository/project/model hub, released artifacts, and exact licence/access wording. Never guess a URL.
5. Prefer HOLD over optimistic inclusion when identity, scope, artifacts, or terms remain unclear. Store HOLD candidates in `records_under_review.json`, never in the displayed catalog.
6. Apply releaseable changes to `models_final.json` and HOLD changes to the under-review register, preferably through a dated idempotent migration for a large refresh.
7. Record accepted, held, rejected, merged, and materially corrected decisions in a dated `evidence/` note.
8. Build, validate, audit links, inspect the rendered preview, and only then consider release.

Access wording must distinguish code, weights, data, API/server, gating, non-commercial terms, and no-licence/all-rights-reserved states. `noncommercial: false` is not proof of a permissive licence.

A promotion from the under-review register must satisfy its recorded `reconsider_when` condition, refresh primary evidence, preserve the stable ID, and pass the full gate. The validator fails if a held ID appears in both stores or leaks into the displayed catalog.

## Chrome fallback for source checks

Use this check during each monthly update and for individual corrections. Keep the automated URL audit intact. After its retry, group unresolved URLs by exact address and retain every affected record ID and field. Include restricted responses, timeouts, network errors, server failures, apparent missing pages, unexpected redirects and pages that require JavaScript. Also use Chrome when the evidence needed to check a claim is missing from the automated response.

1. Open each original public URL in Chrome. Check the final destination, title and relevant passage. Look for an error page behind a successful response, an unrelated redirect, a sign-in wall or a challenge. If a PDF preview is blank, check whether the downloaded document opens and contains the expected text. Respect access controls. If Chrome is unavailable or access remains blocked, record the limitation.
2. Check the claim against current first-party evidence. Check the paper and model identity, released weights, access restrictions and separate licences for code, weights and data. Keep unresolved candidates on HOLD.
3. Save a dated note or table in `evidence/` with the affected IDs and fields, original and final public URLs, automated result, Chrome outcome, source section, checked date and decision. Remove sensitive query parameters and keep any sign-in details out of the evidence. Distinguish a readable source from a supported, contradicted or unresolved claim.
4. Keep a working link. For a moved or missing source, find and check an official replacement before editing the canonical data. If a claim remains uncertain, qualify it or follow this catalogue’s hold or removal rules. Keep the previous `verified` date until the record’s claims are checked. Never replace a failed automated result with a browser success or relax a release check. Report both outcomes and any unresolved issues in the handoff. Rebuild and revalidate changed data and downstream search packages.

## Local verification

```bash
python3 build.py
python3 validate_catalog.py
python3 scripts/audit_links.py --workers 24 --timeout 20
git diff --check
```

The public, agent-neutral harness in [`maintenance/`](maintenance/README.md) runs these gates, full JSON Schema 2020-12 format validation, normalized identity/date checks, report generation, and isolated synthetic fault injection. The checked-in GitHub workflow runs quality gates on changes and a live-link audit on a schedule; its permissions are read-only, except that the scheduled link job may open or update one `link-check` issue, and it contains no deployment job.

`build.py` rebuilds twice and fails if generated artifacts are not byte-stable. Preview validation permits unresolved governance items only as explicit warnings.

Rendered-table regression check: above 900 px, scroll the catalog and verify that the table-header top is exactly aligned with the bottom of the sticky controls. At 900 px and below, controls and table headers must both be static, the table wrapper may scroll horizontally, and the document itself must not overflow. Test at least one wide desktop, 1024 px, 900 px, and 390 px viewport after changing filters, table CSS, fonts, or header content.

The public design is generated from `build_html.py`. Source Sans 3 is self-hosted in `assets/fonts/` under the SIL Open Font License and copied into `docs/assets/fonts/` by `build.py`; do not add a runtime font service or edit the generated HTML. Preserve the shared crisp layout and this index's green identity accent while keeping semantic status colors, table behavior, focus states, and mobile geometry accessible.

Before release, run:

```bash
python3 validate_catalog.py --release
```

Release mode must fail if record verification, catalogue licence, formal publisher identity, versioning, or distribution synchronization is unresolved. Do not weaken the gate to make it green.

## FAIR and fork checklist

A forker must update `resource_metadata.json` to their real landing page, repository, creator, publisher, licence, version, and provenance; rebuild all distributions; and validate the embedded and standalone JSON-LD. Never copy Michaela/ELIXIR identity or imply institutional endorsement without authority. Choose a licence only after confirming rights to the catalog content and code.

Stable URLs, JSON/JSON-LD, schema, checksums, provenance, sitemap/robots, and open protocol access support FAIRness. They do not replace current evidence, a licence, a PID/version policy, or community governance.

For this release line, catalog data/metadata/original documentation are CC BY 4.0 and maintenance/build code is MIT. External artifacts, services, logos, and trademarks retain their own terms. Michaela Liegertová is the individual publisher; IMG CAS is affiliation only, and ELIXIR-CZ is dedication/community context only.

Provenance separates `baseline_commit`/`baseline_commit_url` (the revision from which the refresh was derived) from `release_ref` (the immutable release URL). Keep `release_ref: null` during ordinary preview work. During an explicitly authorized final packaging step, set it to the planned release URL matching `repository/releases/tag/v<resource_version>`; after publication and before announcement, verify that the exact URL resolves. Do not try to embed the hash of the commit that contains itself.

## Publication boundary

Local editing, building, testing, and commits are preparation. Push, merge, Pages deployment, DOI minting, release creation, and public FAIR badges require explicit human approval after the release validator and preview review pass. No agent instruction authorizes publication by itself.

## Monthly reader search checks

The three indexes each build their own offline search. The reader builds its term index from the current published records whenever the page opens. Adding, revising or removing a record needs no manual search entry. After the usual build, check one changed record by ID and by a realistic description of its inputs or result. Confirm that any removed record has disappeared from results and spelling suggestions. Check that a model using an embedding internally stays out of an embedding-output search. Keep under-review records separate from results.

Edit the reader sources, `task_search.js` and `search_terms.json` only when changing search behaviour or vocabulary. Keep record IDs out of the vocabulary. Compare shared terms with the other readers and the Navigator vocabulary. A phrase may have several spellings but should have one meaning within this index. Keep supporting text specific to the claim. Preserve EDAM attribution and the CC BY-SA 4.0 licence on the adapted vocabulary.

Run these checks with the reader's Playwright setup after rebuilding. The task check temporarily adds, changes and removes an in-memory fixture. Also check a misspelling, clear the search and try **Search as keywords** with existing filters on a phone and a desktop.

```sh
python3 -m unittest discover -s maintenance -p 'test_*.py'
node maintenance/check_reader.cjs chromium
node maintenance/check_task_search.cjs
```

The cross-catalogue browser and agent packages are separate snapshots. If data changed, refresh the portal lock and both packages together. Verify the three data hashes and check both Navigator links against that version before publication.
