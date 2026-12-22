
"""Create and evaluate a three-resume manual verification worksheet."""
import csv
import json
from src.config import OUTPUT_DIR

CORE_FIELDS = [
    "candidate_name",
    "skills",
    "years_of_experience",
    "education",
    "strengths",
    "gaps",
]

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results_path = OUTPUT_DIR / "extractions.jsonl"

    if not results_path.exists():
        raise SystemExit("Run python -m src.run_extraction first.")

    records = [
        json.loads(line)
        for line in results_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    template = OUTPUT_DIR / "manual_audit_template.csv"

    if not template.exists():
        raise SystemExit("Manual audit template not found.")

    with template.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    core_rows = [
        row for row in rows
        if row.get("field_checked", "").strip() in CORE_FIELDS
    ]

    audited_files = {row.get("file", "").strip() for row in core_rows}

    if len(audited_files) != 3:
        raise SystemExit(
            f"Expected 3 audited resumes, found {len(audited_files)}."
        )

    problems = []

    for filename in audited_files:
        file_rows = [
            row for row in core_rows
            if row.get("file", "").strip() == filename
        ]
        checked_fields = [
            row.get("field_checked", "").strip()
            for row in file_rows
        ]

        if len(checked_fields) != 6 or set(checked_fields) != set(CORE_FIELDS):
            problems.append(
                f"{filename}: expected exactly the six core fields."
            )

        if len(checked_fields) != len(set(checked_fields)):
            problems.append(f"{filename}: duplicate audit field.")

    for row in core_rows:
        if row.get("error_yes_no", "").strip().lower() not in {"yes", "no"}:
            problems.append(
                f"{row.get('file')} / {row.get('field_checked')}: "
                "error_yes_no must be Yes or No."
            )

    if problems:
        raise SystemExit(
            "Audit worksheet needs correction:\n- " + "\n- ".join(problems)
        )

    errors = [
        row for row in core_rows
        if row["error_yes_no"].strip().lower() == "yes"
    ]

    report = {
        "resumes_manually_checked": sorted(audited_files),
        "core_fields_checked": len(core_rows),
        "error_count": len(errors),
        "error_rate_percent": round(
            len(errors) / len(core_rows) * 100, 2
        ),
        "errors": errors,
        "bonus_skill_evidence_rows": sum(
            1 for row in rows
            if row.get("field_checked", "").strip() == "skill_evidence"
        ),
        "note": "Core-field count excludes bonus skill_evidence rows."
    }

    output = OUTPUT_DIR / "manual_audit_results.json"
    output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
