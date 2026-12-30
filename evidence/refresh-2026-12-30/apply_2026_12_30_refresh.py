#!/usr/bin/env python3
"""Apply the adjudicated 2026-12-30 Biological Foundation Models refresh (v2.6.0 draft), idempotently.

The payload (evidence/refresh-2026-12-30/reviewed_changes.json) records complete,
adversarially adjudicated decisions from reports/adversarial_review.json.
Re-running this script leaves models_final.json, records_under_review.json,
reader_links.json, and resource_metadata.json byte-identical. It never fetches
network sources, publishes, invents verification dates, or edits generated docs/.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAYLOAD_PATH = HERE / "reviewed_changes.json"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def upsert(existing: list[dict], replacements: list[dict], key) -> list[dict]:
    updates = {key(row): row for row in replacements}
    if len(updates) != len(replacements):
        raise ValueError("duplicate IDs in reviewed migration payload")
    result = [updates.pop(key(row), row) for row in existing]
    result.extend(updates.values())
    return result


def main() -> None:
    payload = read_json(PAYLOAD_PATH)
    date = payload["date"]
    version = payload["resource_version"]
    removed = set(payload.get("catalog_remove_ids", []))

    data = upsert(
        [row for row in read_json(ROOT / "models_final.json") if row["id"] not in removed],
        payload["catalog_upserts"],
        lambda row: row["id"],
    )

    register = read_json(ROOT / "records_under_review.json")
    held_remove = set(payload.get("held_remove_ids", []))
    register["entries"] = upsert(
        [entry for entry in register["entries"] if entry["record"]["id"] not in held_remove],
        payload["held_upserts"],
        lambda entry: entry["record"]["id"],
    )
    active_ids = {row["id"] for row in data}
    held_ids = {entry["record"]["id"] for entry in register["entries"]}
    overlap = active_ids & held_ids
    if overlap:
        raise ValueError(f"a stable ID cannot be both displayed and held: {sorted(overlap)}")

    register["record_count"] = len(register["entries"])
    register["date_modified"] = date

    # Update reader_links.json source_notes cleanly and idempotently
    reader_links = read_json(ROOT / "reader_links.json")
    rl_updates = payload.get("reader_links_updates", {})
    source_notes = reader_links.get("source_notes", {})
    for rid in rl_updates.get("source_notes_remove", []):
        source_notes.pop(rid, None)
    for rid, notes in rl_updates.get("source_notes_upsert", {}).items():
        source_notes[rid] = notes
    reader_links["source_notes"] = source_notes

    # Derive counts from the canonical post-edit arrays and payload summary
    summary = payload["summary"]
    counts = Counter(row["audit_state"] for row in data)
    reverified_retained = sum(
        1 for row in payload["catalog_upserts"]
        if row["date_added"] != date and row["id"] not in held_remove and row["verified"] == date
    )
    preserved_date_retained = sum(
        1 for row in payload["catalog_upserts"]
        if row["date_added"] != date and row["id"] not in held_remove and row["verified"] != date
    )

    metadata = read_json(ROOT / "resource_metadata.json")
    metadata.update(
        resource_version=version,
        modified=date,
        evidence_review_date=date,
        baseline_data_date=date,
        baseline_commit=payload["baseline_commit"],
        baseline_commit_url=metadata["repository"] + "/commit/" + payload["baseline_commit"],
        release_ref=None,
    )
    metadata["provenance"] = (
        "The catalogue draws on primary publications, official project pages, repositories, model hubs, "
        "and explicit licence or access statements. The 30 December 2026 review covered all ten modalities "
        "across independent discovery lanes, all 110 held candidates, targeted retained-record updates, "
        "and adversarial cross-catalogue review. "
        f"It adds {summary['added']} records, promotes {summary['promoted']} previously held record (bfm-haiku), "
        f"updates {summary['retained_updated_total']} retained records ({summary['retained_updated_adjudicated']} "
        f"adjudicated updates plus {summary['retained_updated_curator_flagged']} curator-flagged cross-catalogue duplicate), "
        f"refreshes evidence on {summary['holds_refreshed']} held candidates, and places {summary['holds_added_deduplicated']} "
        f"deduplicated candidates on the under-review register. The canonical displayed catalogue contains {len(data)} records; "
        f"{len(register['entries'])} unresolved candidates remain in the separate under-review register. "
        "Unchanged records and narrow link or version updates preserve their prior verification dates. "
        "The public files are built deterministically from the canonical JSON."
    )
    metadata["evidence_statement"] = (
        f"The catalogue contains {len(data)} records. Of these, {counts['verified']} are verified and "
        f"{counts['verified_with_limits']} carry qualifications. Another {len(register['entries'])} candidates remain under review. "
        f"The evidence review on 30 December 2026 covered {summary['added']} new additions, {summary['promoted']} promoted record, "
        f"{reverified_retained} fully re-verified retained records, {preserved_date_retained} narrow link or version updates "
        "preserving original verification dates, and the under-review register. "
        "Consult each record for its evidence and access conditions."
    )

    write_json(ROOT / "models_final.json", data)
    write_json(ROOT / "records_under_review.json", register)
    write_json(ROOT / "reader_links.json", reader_links)
    write_json(ROOT / "resource_metadata.json", metadata)

    print(
        f"Applied {date} ({version}): {len(data)} displayed "
        f"({summary['added']} added, {summary['promoted']} promoted, {summary['retained_updated_total']} updated), "
        f"{len(register['entries'])} held ({summary['holds_refreshed']} refreshed, {summary['holds_added_deduplicated']} new, "
        f"{summary['holds_removed_promoted']} promoted); verified={counts['verified']}, "
        f"verified_with_limits={counts['verified_with_limits']}"
    )


if __name__ == "__main__":
    main()
