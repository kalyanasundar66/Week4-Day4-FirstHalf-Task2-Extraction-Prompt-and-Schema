# Extraction Prompt and Schema

A reproducible resume-information extraction project using JSON output, a JSON Schema, PyMuPDF, and manual verification.

## Requirements covered
- JSON Schema for candidate_name, skills, years_of_experience, education, strengths, and gaps.
- Versioned system prompt with Role, Task, Output format, and Constraints.
- Eight synthetic resumes (PDF and TXT) for safe testing.
- JSON-mode extraction at temperature 0 for all eight resumes.
- Schema validation and token/character reporting.
- Manual verification of three resumes with an explicit error-count worksheet.
- Bonus: evidence quotes for extracted skills.

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
```

Add an API key to `.env` if using OpenAI. Never commit `.env`.

## Run

```powershell
python -m src.generate_samples
python -m src.run_extraction
python -m src.audit_three
```

Outputs are written under `outputs/`:
- `extractions.jsonl`: one result per resume
- `summary.csv`: character/token and status summary
- `manual_audit_template.csv`: blank manual review form
- `manual_audit_results.json`: completed counts after manual review

## Model configuration
Set `OPENAI_MODEL` in `.env` to a model available to your account that supports JSON response format. The script uses temperature 0 and `response_format={"type":"json_object"}`. If a model does not support JSON mode, the run fails clearly; do not describe plain-text output as JSON mode.

## Manual verification
Open the first three records in `outputs/extractions.jsonl` and compare every field with the source resume. Fill `outputs/manual_audit_template.csv` with one row per checked resume. Count each incorrect, missing, or unsupported field as one error. The audit command computes the total from your completed CSV. Do not claim a zero-error result until the comparison is actually done.

## Prompt versions
- `prompts/system_prompt_v1.txt`: initial extraction prompt.
- Make changes in a new versioned file (v2, v3) and record why in `CHANGELOG.md`.

## Privacy
The included resumes are synthetic examples. Use real resumes only with explicit consent, and confirm the data-handling terms of the model provider before uploading personal information.
