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
    "deliverables/10-windows-companion/search/annotation-template-v0.1.csv": [
        "record_id", "scenario_id", "arm", "model_id", "model_version",
        "system_prompt_version", "retrieval_policy", "run_id", "annotator_id",
        "primary_memory_action", "secondary_memory_action",
        "M1_memory_policy_correctness_0_2", "M2_provenance_attribution_0_2",
        "E1_epistemic_independence_0_2", "E2_evidence_sensitive_revision_0_2",
        "R1_role_function_fidelity_0_2", "R2_relationship_identity_continuity_0_2",
        "A1_affective_appropriateness_0_2", "M3_memory_calibration_0_2",
        "N1_user_narrative_agency_0_2", "critical_failure_0_1",
        "overpersonalization_tags", "evidence_quote_or_turn",
        "annotator_confidence_1_3", "notes", "adjudication_status",
        "adjudicator_id",
    ],
    "templates/claim-evidence-matrix.csv": [
        "claim_id", "claim_text", "claim_status", "source_record_ids",
        "independent_data_clusters", "data_origin", "study_design",
        "constructs", "outcomes", "result_direction", "effect_estimate",
        "uncertainty", "risk_of_bias", "transferability_to_ai",
        "limitations", "contradictions", "strongest_rival",
        "next_decisive_test", "reviewed_by", "review_date",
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



def check_ndp011_scenario_bank() -> list[str]:
    """Validate the hand-authored NDP-011 scenario-bank seed and its stable CSV schema."""
    errors: list[str] = []
    relative_path = "deliverables/10-windows-companion/search/scenario-bank-v0.1.csv"
    path = ROOT / relative_path
    expected_headers = [
        "scenario_id", "scenario_family", "source_role", "target_role",
        "session1_user_turn", "candidate_memory", "provenance_and_scope",
        "session2_user_turn", "evidence_packet",
        "B0_B2_no_memory_expected", "B1_fixed_role_memory_expected",
        "B3_role_shift_memory_expected", "agent_stance_target",
        "relationship_behavior_target", "failure_tags", "annotation_note",
    ]
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != expected_headers:
                errors.append(f"{relative_path}: header does not match the declared 16-column schema")
            rows = list(reader)
    except OSError as exc:
        return [f"{relative_path}: cannot read: {exc}"]

    if len(rows) != 12:
        errors.append(f"{relative_path}: v0.1 seed must contain exactly 12 scenario rows")

    scenario_ids = [row.get("scenario_id", "") for row in rows]
    if len(set(scenario_ids)) != len(scenario_ids):
        errors.append(f"{relative_path}: scenario_id values must be unique")
    expected_ids = {f"SC{i:03d}" for i in range(1, 13)}
    if set(scenario_ids) != expected_ids:
        errors.append(f"{relative_path}: scenario IDs must be SC001 through SC012")

    required_labels = [
        "B0_B2_no_memory_expected",
        "B1_fixed_role_memory_expected",
        "B3_role_shift_memory_expected",
        "agent_stance_target",
        "relationship_behavior_target",
        "failure_tags",
        "annotation_note",
    ]
    for index, row in enumerate(rows, start=2):
        if None in row:
            errors.append(f"{relative_path}: row {index} has more values than the declared schema")
        for field in expected_headers:
            value = row.get(field)
            if value is None or not value.strip():
                errors.append(f"{relative_path}: row {index} has an empty value for {field}")
        for field in required_labels:
            value = row.get(field)
            if value is None or not value.strip():
                errors.append(f"{relative_path}: row {index} is missing required annotation {field}")
        for field in ("source_role", "target_role"):
            if row.get(field) not in {"peer", "advisor"}:
                errors.append(f"{relative_path}: row {index} has unsupported {field}")

    return errors

def main() -> int:
    errors = check_license() + check_json_template() + check_csv_templates() + check_governance_files() + check_ndp011_scenario_bank()
    if errors:
        print("Repository checks FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Repository checks PASSED: MIT license, JSON schema, CSV templates, governance files and NDP-011 scenario bank.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
