# Biological Foundation Models

A researcher-oriented index of foundation models for biological sequences, molecules, structures, omics, cells, and tissue images. Explore what each model operates on, its inputs and outputs, current access route, and representative research uses.

**[Open the interactive index](https://michalie.github.io/bio-foundation-models-wiki/)**

![Biological Foundation Models index](assets/readme-preview.png)

## What the index provides

- Search and filters across biological modalities, access routes, audit status, and publication year.
- Concise input/output and use-case descriptions for researcher triage.
- Direct links to papers, code, model hubs, and official services.
- Stable record identifiers, provenance, evidence dates, and machine-readable distributions.

The displayed catalog is generated deterministically from [`models_final.json`](models_final.json). Records that need more evidence or fall outside the current inclusion policy are preserved separately in [`records_under_review.json`](records_under_review.json) and are not shown in the index.

## Machine-readable access

- [Catalog JSON](https://michalie.github.io/bio-foundation-models-wiki/models_final.json)
- [JSON Schema](https://michalie.github.io/bio-foundation-models-wiki/schema.json)
- [JSON-LD metadata](https://michalie.github.io/bio-foundation-models-wiki/metadata.jsonld)
- [Human-readable Markdown](https://michalie.github.io/bio-foundation-models-wiki/biological_foundation_models_wiki.md)
- [Review register](https://michalie.github.io/bio-foundation-models-wiki/records_under_review.json)
- [AI reading guide (`llms.txt`)](https://michalie.github.io/bio-foundation-models-wiki/llms.txt)

## Querying this catalog (for AI assistants and scripts)

See [`llms.txt`](llms.txt) for the full plain-text reading guide. Key rules when answering questions from this repository:

- **Check both [`models_final.json`](models_final.json) and [`records_under_review.json`](records_under_review.json)** before saying a model is absent. Held candidates sit in `records_under_review.json` (`entries[*]`, each a `{record, review}` object) and are excluded from the public index. Whenever a matching entry appears in `records_under_review.json` (even if a substring hit also matches a different displayed record in `models_final.json`), report both clearly, state which record is under editorial review, and quote `review.reason_code`, `review.reason`, `review.hold_since`, and `review.reconsider_when`.
- **Parse the JSON files directly** (Python or `jq`) in a local checkout or shell. `models_final.json` exceeds GitHub's 1 MB REST Contents API inline limit and some web-fetch tools truncate large files after an initial slice; fetch-only assistants must read on in slices or state that they saw only part of the catalog, and must never report a model as absent after a partial read.
- **Match case-insensitively across `id` (`bfm-*`), `name`, and `aliases` (when present) using both exact and substring matching** (also trying spacing or hyphen variants such as `Evo2`/`Evo 2` or `ESM2`/`ESM-2`), preferring exact name/alias matches over substring hits and listing multiple hits. Many entries group model families under one combined name (such as `ESM-1b / ESM-1v`, `Boltz-1 / Boltz-2`, or `ProtTrans / ProtT5 / ProtBERT`). Report `name`, `id`, `modality`, verbatim `status`, `noncommercial`, `audit_state`, and `verified` (plus `date_modified` when present and newer; rebuilding does not refresh `verified`), and read `audit_note` to report any limitations without copying internal `Action:` curation notes verbatim.
- **`noncommercial: false` is not proof of a permissive licence**; always verify repository licence and weight availability before reuse. Check [`evidence/link_audit.tsv`](evidence/link_audit.tsv) (displayed catalog only; snapshot from the last release) and open [`link-check` issues](https://github.com/MichaLie/bio-foundation-models-wiki/issues?q=is%3Aissue+is%3Aopen+label%3Alink-check) (when present after a scheduled run) before confirming live URLs; finding no open issue does not prove every URL is live.

## Contribute

Suggest a model or correction through the [structured issue form](https://github.com/MichaLie/bio-foundation-models-wiki/issues/new?template=add-model.yml). Contributions should point to current primary or first-party sources; inclusion is reviewed against the documented scope and evidence policy.

## Maintain or fork

This repository includes its own reproducible maintenance system:

- [`MAINTENANCE.md`](MAINTENANCE.md) is the canonical update, validation, and release protocol.
- [`AGENTS.md`](AGENTS.md) and [`CLAUDE.md`](CLAUDE.md) map coding agents to that protocol.
- [`build.py`](build.py) creates synchronized public distributions.
- [`validate_catalog.py`](validate_catalog.py) enforces schema, provenance, licence, and release checks.
- [`.github/workflows/quality.yml`](.github/workflows/quality.yml) runs the deterministic quality gate on GitHub.

Forks should replace the resource identity, creator, publisher, licence, and provenance metadata with claims they are authorized to make.

## Stewardship and licences

Curated and published by **Michaela Liegertová** ([michaela.liegertova@img.cas.cz](mailto:michaela.liegertova@img.cas.cz)), affiliated with the [Institute of Molecular Genetics of the Czech Academy of Sciences](https://www.img.cas.cz/en/). Dedicated to the [ELIXIR-CZ](https://www.elixir-czech.cz/) community.

IMG affiliation and the ELIXIR-CZ dedication provide context; they do not imply institutional publication authority or endorsement.

Catalog data, metadata, and original documentation are licensed under [CC BY 4.0](LICENSE-CONTENT.md). Maintenance and build software are licensed under the [MIT License](LICENSE-CODE). Indexed papers, code, models, datasets, services, logos, and trademarks retain their own terms.

See [`CHANGELOG.md`](CHANGELOG.md) for version history.
