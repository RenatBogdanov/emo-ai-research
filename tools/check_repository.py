#!/usr/bin/env python3
"""Small, dependency-free checks for the Natural Digital Personality repository."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_HEADERS = {
    "templates/search-log.csv": [
        "search_id", "database", "platform_or_interface_version",
        "run_datetime_utc", "exact_query", "filters", "year_range",
        "language", "records_found", "export_filename", "export_sha256",
        "duplicates_removed", "records_after_dedup",
        "title_abstract_screened", "full_text_assessed", "included",
        "excluded", "exclusion_reasons", "reviewer_id", "protocol_version",
        "notes",
    ],
    "templates/screening-log.csv": [
        "source_record_id", "title", "doi_or_url", "metadata_status",
        "metadata_check_source", "metadata_check_date",
        "title_abstract_decision", "title_abstract_reason",
        "full_text_status", "full_text_decision", "exclusion_reason",
        "data_origin", "topic_clusters", "reviewer_primary",
        "reviewer_secondary", "conflict_resolution",
        "publication_version_linked_to", "notes",
    ],
    "templates/claim-evidence-matrix.csv": [
        "claim_id", "claim_text", "claim_status", "source_record_ids",
        "independent_data_clusters", "data_origin", "study_design",
        "constructs", "outcomes", "result_direction", "effect_estimate",
        "uncertainty", "risk_of_bias", "transferability_to_ai",
        "limitations", "contradictions", "strongest_rival",
        "next_decisive_test", "reviewed_by", "review_date",
    ],    "templates/measure-evidence-matrix.csv": [
        "measure_id",
        "source_id",
        "measure_name",
        "construct_definition",
        "target_agent_role",
        "application_domain",
        "modality",
        "interaction_horizon",
        "unit_of_analysis",
        "evaluator_type",
        "data_origin",
        "item_or_metric_type",
        "content_validity",
        "structural_validity",
        "internal_consistency",
        "test_retest_or_interrater",
        "convergent_validity",
        "discriminant_validity",
        "criterion_validity",
        "predictive_validity",
        "cross_validation_or_invariance",
        "responsiveness_or_temporal_sensitivity",
        "sample_size",
        "independent_cohorts",
        "behavioral_trace",
        "task_or_game_outcome",
        "human_outcome",
        "benchmark_environment",
        "judge_type",
        "data_availability",
        "code_availability",
        "license_status",
        "transferability_notes",
        "limitations",
        "reviewer_id",
        "full_text_status",
        "screening_status",
        "notes",
    ],
}


def check_json_template() -> list[str]:
    errors: list[str] = []
    path = ROOT / "templates/extraction-card.v2.template.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path.relative_to(ROOT)}: invalid JSON: {exc}"]

    required_groups = {
        "bibliographic", "provenance", "study", "findings",
        "risk_of_bias", "screening", "classification", "audit",
    }
    missing = required_groups.difference(data)
    if data.get("schema_version") != "2.0":
        errors.append("extraction-card.v2.template.json: schema_version must be 2.0")
    if missing:
        errors.append(
            "extraction-card.v2.template.json: missing groups: "
            + ", ".join(sorted(missing))
        )
    if data.get("study", {}).get("data_origin") != "unknown":
        errors.append("extraction-card.v2.template.json: blank data_origin default must be unknown")
    return errors


def check_csv_templates() -> list[str]:
    errors: list[str] = []
    for relative_path, expected in EXPECTED_HEADERS.items():
        path = ROOT / relative_path
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as stream:
                rows = list(csv.reader(stream))
        except OSError as exc:
            errors.append(f"{relative_path}: cannot read: {exc}")
            continue
        if not rows:
            errors.append(f"{relative_path}: missing header row")
            continue
        if rows[0] != expected:
            errors.append(f"{relative_path}: header does not match the declared schema")
        if len(set(rows[0])) != len(rows[0]):
            errors.append(f"{relative_path}: duplicate column names")
        if len(rows) > 1:
            errors.append(f"{relative_path}: template must contain a header only")
    return errors


def check_measure_evidence_deliverable() -> list[str]:
    errors: list[str] = []
    relative_path = "deliverables/03-evidence-matrix/NDP-010-measure-evidence-matrix.csv"
    path = ROOT / relative_path
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            rows = list(reader)
            headers = reader.fieldnames or []
    except OSError as exc:
        return [f"{relative_path}: cannot read: {exc}"]

    expected = EXPECTED_HEADERS["templates/measure-evidence-matrix.csv"]
    if headers != expected:
        errors.append(f"{relative_path}: header does not match the extraction template")
        return errors
    if not rows:
        errors.append(f"{relative_path}: expected at least one pilot extraction row")

    seen_ids: set[str] = set()
    for row_number, row in enumerate(rows, start=2):
        measure_id = (row.get("measure_id") or "").strip()
        source_id = (row.get("source_id") or "").strip()
        if not measure_id:
            errors.append(f"{relative_path}:{row_number}: missing measure_id")
        elif measure_id in seen_ids:
            errors.append(f"{relative_path}:{row_number}: duplicate measure_id {measure_id}")
        seen_ids.add(measure_id)
        if not source_id:
            errors.append(f"{relative_path}:{row_number}: missing source_id")
        if not (row.get("full_text_status") or "").strip():
            errors.append(f"{relative_path}:{row_number}: missing full_text_status")
        if not (row.get("screening_status") or "").strip():
            errors.append(f"{relative_path}:{row_number}: missing screening_status")
    return errors


def check_license() -> list[str]:
    errors: list[str] = []
    path = ROOT / "LICENSE"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"LICENSE: cannot read: {exc}"]

    required_phrases = [
        "MIT License",
        "Copyright (c) 2026 Renat Bogdanov",
        "Permission is hereby granted, free of charge",
        'THE SOFTWARE IS PROVIDED "AS IS"',
    ]
    for phrase in required_phrases:
        if phrase not in text:
            errors.append(f"LICENSE: missing expected MIT text: {phrase}")
    return errors


def check_governance_files() -> list[str]:
    errors: list[str] = []
    required = [
        "LICENSE", "AGENTS.md", "CONTRIBUTING.md", "REVIEW.md", "LOG.md",
        "SOURCES.md", "REVIEW_HISTORY.md",
        ".github/pull_request_template.md",
        ".github/ISSUE_TEMPLATE/report.yml",
        "docs/13-research-governance.md",
    ]
    for item in required:
        if not (ROOT / item).is_file():
            errors.append(f"missing governance file: {item}")
    return errors


def main() -> int:
    errors = check_license() + check_json_template() + check_csv_templates() + check_measure_evidence_deliverable() + check_governance_files()
    if errors:
        print("Repository checks FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Repository checks PASSED: MIT license, JSON templates, extraction CSV schemas, NDP-010 pilot evidence matrix and governance files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
