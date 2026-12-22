# Task 2: Extraction Prompt and Schema

A resume information extraction project using **Google Gemini, JSON Schema, structured output, and manual verification**.

The objective is to extract structured candidate information from PDF and TXT resumes using a carefully designed system prompt and a predefined JSON schema. The project also validates generated JSON and measures extraction errors through manual verification.

## 1. Project Objectives

- Design a JSON Schema for structured resume information extraction.
- Write a system prompt with Role, Task, Output Format, and Constraints.
- Prevent the model from inventing or assuming information.
- Use `null` when scalar information is missing and empty arrays when list information is missing.
- Process eight synthetic resumes using Gemini JSON structured output at temperature 0.
- Validate generated output against the JSON Schema.
- Manually verify three resumes and calculate the extraction error count.
- Version and commit the extraction prompt.
- Implement the bonus challenge: evidence quotes supporting extracted skills.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini API | Resume information extraction |
| google-genai | Gemini API integration |
| Gemini 3.5 Flash Lite | Language model used |
| JSON Schema | Structured output definition and validation |
| jsonschema | Local JSON Schema validation |
| PyMuPDF | PDF text extraction |
| python-dotenv | Environment variable management |
| tiktoken | Input token estimation |
| CSV / JSONL | Extraction results and audit reporting |
| Git and GitHub | Version control |

## 3. Project Structure

```text
Week4-Day4-FirstHalf-Task2-Extraction-Prompt-and-Schema/
│
├── data/
│   └── resumes/
│       ├── README.md
│       ├── resume_01.txt
│       ├── resume_02.pdf
│       ├── resume_03.txt
│       ├── resume_04.pdf
│       ├── resume_05.txt
│       ├── resume_06.pdf
│       ├── resume_07.txt
│       └── resume_08.pdf
│
├── schemas/
│   └── resume_schema.json
│
├── prompts/
│   ├── system_prompt_v1.txt
│   └── CHANGELOG.md
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── resume_reader.py
│   ├── token_counter.py
│   ├── generate_samples.py
│   ├── extractor.py
│   ├── run_extraction.py
│   ├── audit_three.py
│   └── test_gemini.py
│
├── outputs/
│   ├── extractions.jsonl
│   ├── summary.csv
│   ├── manual_audit_template.csv
│   └── manual_audit_results.json
│
├── .env.example
├── .gitignore
├── requirements.txt
├── CHANGELOG.md
└── README.md
```

## 4. JSON Schema Design

File: `schemas/resume_schema.json`

The schema defines the following six required extraction fields:

| Field | Data type | Description |
|---|---|---|
| candidate_name | String or null | Candidate's name |
| skills | Array of strings | Technical and professional skills |
| years_of_experience | Number or null | Total professional experience in years |
| education | Array of strings | Qualifications and institutions |
| strengths | Array of strings | Evidence-supported strengths |
| gaps | Array of strings | Missing or unclear resume information |

### Bonus schema field

An additional field, `skill_evidence`, was added to support evidence-based extraction.

Each item contains:

- `skill`: The extracted skill.
- `evidence`: A supporting quotation copied from the resume, or null if direct evidence is unavailable.

The schema uses:

- `null` for missing scalar values.
- `[]` for missing list values.
- `additionalProperties: false` to prevent unexpected fields.
- JSON Schema Draft 2020-12 for validation.

## 5. System Prompt Design

File: `prompts/system_prompt_v1.txt`

The system prompt contains four main sections.

### Role

Act as a careful resume information extraction assistant. Extract facts without ranking candidates or making hiring decisions.

### Task

Extract:

- Candidate name
- Skills
- Years of experience
- Education
- Strengths
- Gaps
- Skill evidence

### Output Format

Return exactly one valid JSON object matching the API-provided JSON Schema. Do not include Markdown fences or explanatory text.

### Constraints

- Never invent, assume, embellish, or infer unsupported facts.
- Use null for missing scalar values.
- Use empty arrays for missing list values.
- Do not calculate experience from ambiguous dates.
- Include only skills supported by resume content.
- Ensure strengths are evidence-based.
- Describe gaps as missing or unclear information, not personal weaknesses.
- Provide a supporting quotation for each extracted skill.
- Do not include unnecessary personal contact information.
- Follow the JSON Schema exactly.

## 6. Gemini Structured Output Configuration

The extraction pipeline uses the Google Gemini API with structured JSON output.

Configuration:

| Setting | Value |
|---|---|
| Model | `gemini-3.5-flash-lite` |
| Output MIME type | `application/json` |
| Temperature | `0` |
| Response schema | `schemas/resume_schema.json` |
| System instruction | `prompts/system_prompt_v1.txt` |

The implementation uses:

- `response_mime_type="application/json"`
- `response_json_schema`
- Local JSON parsing
- Independent JSON Schema validation

Every successfully extracted resume is checked against the schema before being recorded as successful.

## 7. Dataset

Eight synthetic resumes were generated for testing.

| Resume | Format |
|---|---|
| resume_01 | TXT |
| resume_02 | PDF |
| resume_03 | TXT |
| resume_04 | PDF |
| resume_05 | TXT |
| resume_06 | PDF |
| resume_07 | TXT |
| resume_08 | PDF |

The dataset contains four PDF resumes and four TXT resumes.

Only dummy/synthetic resume information is used in this project.

## 8. Execution

### Environment setup

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create the local environment file:

```powershell
Copy-Item .env.example .env
```

Configure `.env` with your own Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never commit the actual `.env` file or expose the API key.

### Generate synthetic resumes

```powershell
python -m src.generate_samples
```

### Run extraction

```powershell
python -m src.run_extraction
```

### Run manual audit

```powershell
python -m src.audit_three
```

Compare the model output with the original resumes, complete the generated audit worksheet, and rerun the audit command to calculate the error count.

The audit script validates the six required core fields for each of the three manually reviewed resumes. Bonus `skill_evidence` rows are counted separately.

## 9. Extraction Results

All eight resumes were processed successfully using Gemini structured JSON output at temperature 0.

### Overall results

| Metric | Result |
|---|---:|
| Total resumes | 8 |
| Successful extractions | 8 |
| Failed extractions | 0 |
| Success rate | 100% |
| Total estimated input tokens | 515 |
| Total API tokens reported | 6,324 |

### Per-resume token results

| Resume | Input tokens (estimated) | API total tokens |
|---|---:|---:|
| resume_01.txt | 77 | 805 |
| resume_02.pdf | 75 | 870 |
| resume_03.txt | 63 | 747 |
| resume_04.pdf | 48 | 745 |
| resume_05.txt | 64 | 801 |
| resume_06.pdf | 57 | 743 |
| resume_07.txt | 53 | 751 |
| resume_08.pdf | 78 | 862 |
| **Total** | **515** | **6,324** |

API token totals are the usage values reported by Gemini for the individual extraction calls. Input token estimates are calculated locally and are not directly equivalent to API total tokens.

### Execution reliability

Some initial requests encountered temporary Gemini service availability errors (503). The extraction pipeline was rerun with retry handling and successful-result skipping.

The final recorded batch contained eight successful extractions and zero failures.

## 10. Manual Verification and Error Analysis

Three resumes were manually compared against their corresponding extraction results:

- `resume_01.txt`
- `resume_02.pdf`
- `resume_03.txt`

Six required core fields were checked for each resume:

1. `candidate_name`
2. `skills`
3. `years_of_experience`
4. `education`
5. `strengths`
6. `gaps`

### Manual audit results

| Metric | Result |
|---|---:|
| Distinct resumes manually checked | 3 |
| Core fields checked | 18 |
| Extraction errors identified | 2 |
| Observed error rate | 11.11% |
| Bonus `skill_evidence` audit rows | 0 |

**Observed manual error count: 2**

### Identified errors

| Resume | Field | Error type | Reviewer finding |
|---|---|---|---|
| `resume_01.txt` | `gaps` | Unsupported gap | Contact details are not a requested extraction field, and the prompt says not to include unnecessary personal contact information. Their absence should not be reported as a gap. |
| `resume_02.pdf` | `gaps` | Unsupported gap | The resume states graduation in 2020 and employment beginning in 2021. There is no evidence that earlier employment history is missing. The separate note about missing project metrics is supported. |

### Error rate calculation

```text
Error rate = (Error count / Core fields checked) × 100

           = (2 / 18) × 100

           = 11.11%
```

The audit checked all six required core fields for each of the three selected resumes. The two unsupported gap statements were marked as extraction errors. No bonus `skill_evidence` rows were included in the manual audit worksheet; they are excluded from the 18 core-field checks.

This result applies only to the 18 manually checked fields. It does not establish the error rate across every field in all eight resumes.

The audit results are saved in:

- `outputs/manual_audit_template.csv`
- `outputs/manual_audit_results.json`

## 11. Bonus Challenge: Skill Evidence

The bonus requirement was implemented through the `skill_evidence` field.

Example structure:

```json
{
  "skill": "Python",
  "evidence": "Skills: Python, SQL, Power BI, Excel, pandas."
}
```

The evidence field links extracted skills to supporting resume text.

This improves traceability and helps a reviewer check whether a skill was actually mentioned in the original resume.

The extractor also checks that every extracted skill has a corresponding `skill_evidence` entry.

The bonus field is implemented in the schema, prompt, and extraction pipeline. No `skill_evidence` rows were included in the final manual audit worksheet; the reported bonus audit-row count is therefore 0.

## 12. Prompt Versioning

The extraction prompt is maintained separately from the Python implementation.

Current prompt version:

`prompts/system_prompt_v1.txt`

Prompt changes are documented in:

`prompts/CHANGELOG.md`

The project changes have been committed through Git with descriptive commit messages on the feature branch:

`feature/extraction-prompt-schema`

The prompt and schema are maintained as separate files so they can be reviewed and updated independently.

## 13. Output Files

| File | Purpose |
|---|---|
| `outputs/extractions.jsonl` | Structured extraction result for each resume |
| `outputs/summary.csv` | Character counts, token usage, and extraction status |
| `outputs/manual_audit_template.csv` | Manual verification worksheet |
| `outputs/manual_audit_results.json` | Final manual audit counts and errors |

## 14. Key Learnings

- JSON Schema provides a consistent structure for extracting information from resumes.
- Structured output helps enforce the expected JSON format.
- Temperature 0 supports consistent extraction settings.
- Explicit prompt constraints help reduce unsupported assumptions.
- Local schema validation provides an additional check beyond model-generated JSON.
- Manual verification is necessary because valid JSON does not guarantee factual correctness.
- Evidence quotations improve traceability between extracted skills and source documents.
- Retry handling helps manage temporary API availability errors.
- Separating required audit fields from bonus checks makes evaluation results clearer.

## 15. Conclusion

The Extraction Prompt and Schema project successfully processed eight synthetic resumes using Gemini structured JSON output at temperature 0.

The extraction results were saved in JSONL and CSV formats and validated against the designed JSON Schema.

Three resumes were manually reviewed, covering all six required core fields per resume. A total of 18 core fields were checked, and two unsupported gap statements were identified as extraction errors, resulting in an observed error rate of 11.11%.

The corrected audit script validates the completeness of the required fields and reports bonus skill evidence audit rows separately. The final worksheet contains zero bonus audit rows.

The project implements the bonus `skill_evidence` field, providing supporting quotations for extracted skills and improving extraction traceability.

**Final reported results: 8/8 successful extractions, 3 resumes manually reviewed, 18 core fields checked, 2 observed errors, and an 11.11% observed error rate.**