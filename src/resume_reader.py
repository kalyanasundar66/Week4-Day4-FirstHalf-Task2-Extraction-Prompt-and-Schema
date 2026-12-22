"""Read and clean PDF/TXT resumes."""
from pathlib import Path
import re
import pymupdf as fitz

def clean_resume_text(text: str) -> str:
    if not text or not text.strip():
        return ""
    lines = []
    for raw_line in text.replace("\x00", " ").splitlines():
        line = re.sub(r"\s+", " ", raw_line).strip()
        if not line:
            continue
        # Remove common standalone page labels and page-number lines.
        if re.fullmatch(r"(?:page\s+)?\d+(?:\s*(?:of|/)\s*\d+)?", line, re.I):
            continue
        lines.append(line)
    # Collapse repeated horizontal whitespace while retaining paragraph boundaries.
    return "\n".join(lines).strip()

def read_resume(path: str | Path) -> tuple[str, str | None]:
    path = Path(path)
    suffix = path.suffix.lower()
    try:
        if suffix == ".pdf":
            with fitz.open(path) as doc:
                text = "\n".join(page.get_text("text") for page in doc)
            cleaned = clean_resume_text(text)
            if not cleaned:
                return "", (
                    f"No selectable text found in {path.name}. It may be empty or scanned; "
                    "OCR is not enabled in this project. Use a text-based PDF or provide a TXT file."
                )
            return cleaned, None
        if suffix in {".txt", ".text"}:
            cleaned = clean_resume_text(path.read_text(encoding="utf-8", errors="replace"))
            if not cleaned:
                return "", f"{path.name} is empty after text cleaning."
            return cleaned, None
        return "", f"Unsupported file type: {suffix}. Use PDF or TXT."
    except (OSError, fitz.FileDataError, RuntimeError) as exc:
        return "", f"Could not read {path.name}: {exc}"
