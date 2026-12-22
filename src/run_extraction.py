
"""Run extraction over resumes, skipping previously successful files."""

import csv
import json
import time
from datetime import datetime, timezone

from src.config import RESUMES_DIR, OUTPUT_DIR, MODEL
from src.resume_reader import read_resume
from src.token_counter import count_tokens
from src.extractor import extract_resume


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    jsonl_path = OUTPUT_DIR / "extractions.jsonl"
    summary_path = OUTPUT_DIR / "summary.csv"

    files = sorted([
        *RESUMES_DIR.glob("*.pdf"),
        *RESUMES_DIR.glob("*.txt")
    ])

    if not files:
        raise SystemExit("No PDF/TXT resumes found.")

    # Preserve previously successful extractions.
    previous = {}

    if jsonl_path.exists():
        for line in jsonl_path.read_text(
            encoding="utf-8"
        ).splitlines():
            if line.strip():
                item = json.loads(line)
                previous[item["file"]] = item

    records = []

    for path in files:

        # Skip resumes that were already successfully processed.
        if (
            path.name in previous
            and previous[path.name]["status"] == "success"
        ):
            print(f"Skipping successful: {path.name}")
            records.append(previous[path.name])
            continue

        print(f"Processing {path.name} ...")

        text, read_error = read_resume(path)
        input_tokens = count_tokens(text, MODEL)

        result = {}
        error = read_error
        api_tokens = None

        if not error:
            for attempt in range(3):
                try:
                    result, error, api_tokens = extract_resume(text)
                    break

                except Exception as exc:
                    error = str(exc)

                    if attempt < 2:
                        wait = 10 * (2 ** attempt)
                        print(f"Retrying in {wait} seconds...")
                        time.sleep(wait)

        record = {
            "file": path.name,
            "characters": len(text),
            "input_tokens_estimate": input_tokens,
            "api_total_tokens": api_tokens,
            "status": "success" if error is None else "error",
            "error": error,
            "extraction": result,
            "run_timestamp_utc": datetime.now(
                timezone.utc
            ).isoformat()
        }

        records.append(record)

        print(f"Status: {record['status']}")

        if error:
            print("ERROR:", error)

        # Save after every resume to prevent losing progress.
        with jsonl_path.open("w", encoding="utf-8") as f:
            for item in records:
                f.write(
                    json.dumps(item, ensure_ascii=False) + "\n"
                )

    # Final save: include every successful and failed record,
    # including previously successful files that were skipped.
    with jsonl_path.open("w", encoding="utf-8") as f:
        for item in records:
            f.write(
                json.dumps(item, ensure_ascii=False) + "\n"
            )

    # Save summary.
    with summary_path.open(
        "w", newline="", encoding="utf-8"
    ) as f:

        fields = [
            "file",
            "characters",
            "input_tokens_estimate",
            "api_total_tokens",
            "status",
            "error"
        ]

        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()

        for item in records:
            writer.writerow({
                key: item.get(key, "")
                for key in fields
            })

    successful = sum(
        item["status"] == "success" for item in records
    )

    print("\nExtraction Summary")
    print("==================")
    print(f"Total resumes: {len(records)}")
    print(f"Successful: {successful}")
    print(f"Failed: {len(records) - successful}")


if __name__ == "__main__":
    main()