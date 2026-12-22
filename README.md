# Extraction Prompt and Schema

A reproducible resume-information extraction project using the Google Gemini API, JSON Schema, PyMuPDF, and manual verification.

## Requirements covered
- JSON Schema for candidate_name, skills, years_of_experience, education, strengths, and gaps.
- Versioned system prompt with Role, Task, Output format, and Constraints.
- Eight synthetic resumes (PDF and TXT) for safe testing.
- Gemini structured JSON output at temperature 0 for all eight resumes.
- Independent JSON Schema validation and token/character reporting.
- Manual verification of three resumes with an explicit error-count worksheet.
- Bonus: evidence quotes for extracted skills.

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Create a Gemini API key in [Google AI Studio](https://aistudio.google.com/apikey), then add it to `.env`:

```env
GEMINI_API_KEY=your_google_ai_studio_key
GEMINI_MODEL=gemini-3.8-flash
```

Do not commit `.env`. Use a model shown as available to your project in AI Studio. Free-tier eligibility and quotas vary by account, project, region, and model; check the [AI Studio rate limits](https://aistudio.google.com/rate-limit). Do not enable billing if you intend to stay on the free tier.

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

## Gemini structured output

The extractor uses `google-genai`, `temperature=0`, `response_mime_type="application/json"`, and `response_json_schema`. It also validates every parsed result locally against `schemas/resume_schema.json`. A schema-conforming JSON response does not guarantee factual correctness; manually verify three resumes against their source files.

## Manual verification

Open the first three records in `outputs/extractions.jsonl` and compare every field with the source resume. Fill `outputs/manual_audit_template.csv` with one row per checked field. Count each incorrect, missing, or unsupported field as one error. The audit command computes the total from your completed CSV. Do not claim a zero-error result until the comparison is actually done.

## Prompt versions

- `prompts/system_prompt_v1.txt`: initial extraction prompt.
- Make changes in a new versioned file (v2, v3) and record why in `prompts/CHANGELOG.md`.

## Privacy

The included resumes are synthetic examples. Gemini API free-tier data handling may differ from paid-tier handling; review Google's current terms before sending personal resumes. Use real resumes only with explicit consent. Avoid sending real candidate personal data to a free-tier service unless you have permission and have assessed the provider's data practices.
