"""Create and evaluate a three-resume manual verification worksheet."""
import csv
import json
from pathlib import Path
from src.config import OUTPUT_DIR

FIELDS = [
    "file", "field_checked", "expected_value_or_fact", "model_value",
    "error_yes_no", "error_type", "reviewer_note"
]

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results_path = OUTPUT_DIR / "extractions.jsonl"
    if not results_path.exists():
        raise SystemExit("Run python -m src.run_extraction first.")
    records = [json.loads(line) for line in results_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    first_three = records[:3]
    template = OUTPUT_DIR / "manual_audit_template.csv"
    if not template.exists():
        with template.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            for record in first_three:
                writer.writerow({
                    "file": record["file"], "field_checked": "", "expected_value_or_fact": "",
                    "model_value": "", "error_yes_no": "", "error_type": "", "reviewer_note": ""
                })
        print(f"Created {template}. Compare model output to each source resume and add one row per checked field.")
        print("Use error_yes_no=Yes only when an actual extraction error is found.")
        return

    rows = list(csv.DictReader(template.open(encoding="utf-8-sig", newline="")))
    if not rows or any(not row.get("field_checked", "").strip() for row in rows):
        print(f"Worksheet exists but is not completed: {template}")
        print("Fill field_checked and error_yes_no for every audited field, then rerun.")
        return
    audited_files = {row.get("file", "") for row in rows}
    if len(audited_files) < 3:
        print("Audit at least three distinct resumes before calculating the final error count.")
        return
    errors = [row for row in rows if row.get("error_yes_no", "").strip().lower() in {"yes", "y", "true", "1"}]
    report = {
        "resumes_manually_checked": sorted(audited_files),
        "fields_checked": len(rows),
        "error_count": len(errors),
        "errors": errors,
        "note": "Count is based on the manually completed worksheet."
    }
    out = OUTPUT_DIR / "manual_audit_results.json"
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
