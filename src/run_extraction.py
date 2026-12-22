"""Run extraction over all supported sample resume files."""
import csv
import json
from datetime import datetime, timezone
from src.config import RESUMES_DIR, OUTPUT_DIR, MODEL
from src.resume_reader import read_resume
from src.token_counter import count_tokens
from src.extractor import extract_resume

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted([*RESUMES_DIR.glob("*.pdf"), *RESUMES_DIR.glob("*.txt")])
    if not files:
        raise SystemExit("No PDF/TXT resumes found. Run: python -m src.generate_samples")

    records, summary_rows = [], []
    for path in files:
        print(f"Processing {path.name} ...")
        text, read_error = read_resume(path)
        prompt_tokens = count_tokens(text, MODEL)
        if read_error:
            result, error, api_tokens = {}, read_error, None
        else:
            try:
                result, error, api_tokens = extract_resume(text)
            except Exception as exc:
                result, error, api_tokens = {}, f"Extraction failed: {exc}", None

        record = {
            "file": path.name,
            "characters": len(text),
            "input_tokens_estimate": prompt_tokens,
            "api_total_tokens": api_tokens,
            "status": "success" if error is None else "error",
            "error": error,
            "extraction": result,
            "run_timestamp_utc": datetime.now(timezone.utc).isoformat(),
        }
        records.append(record)
        summary_rows.append({
            "file": path.name,
            "characters": len(text),
            "input_tokens_estimate": prompt_tokens,
            "api_total_tokens": api_tokens if api_tokens is not None else "",
            "status": record["status"],
            "error": error or "",
        })
        print(f"  chars={len(text)} input_tokens~{prompt_tokens} status={record['status']}")
        if error:
            print(f"  ERROR: {error}")

    jsonl_path = OUTPUT_DIR / "extractions.jsonl"
    with jsonl_path.open("w", encoding="utf-8") as f:
        for item in records:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    with (OUTPUT_DIR / "summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)
    print(f"\nCompleted {len(records)} resumes. Results: {jsonl_path}")

if __name__ == "__main__":
    main()
