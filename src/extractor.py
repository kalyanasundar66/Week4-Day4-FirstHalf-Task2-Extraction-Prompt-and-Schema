"""LLM extraction with JSON mode and independent schema validation."""
import json
from openai import OpenAI
from jsonschema import Draft202012Validator
from src.config import API_KEY, MODEL, PROMPT_PATH, SCHEMA_PATH

def load_assets():
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    prompt = PROMPT_PATH.read_text(encoding="utf-8")
    Draft202012Validator.check_schema(schema)
    return prompt, schema

def extract_resume(resume_text: str) -> tuple[dict, str | None, int | None]:
    if not API_KEY:
        raise RuntimeError("OPENAI_API_KEY is missing. Add it to the local .env file.")
    prompt, schema = load_assets()
    client = OpenAI(api_key=API_KEY)
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": "Extract facts from this resume text only:\n\n" + resume_text},
        ],
    )
    raw = response.choices[0].message.content or ""
    usage_tokens = response.usage.total_tokens if response.usage else None
    try:
        result = json.loads(raw)
    except json.JSONDecodeError as exc:
        return {}, f"Invalid JSON: {exc}", usage_tokens
    errors = list(Draft202012Validator(schema).iter_errors(result))
    if errors:
        message = "; ".join(
            f"{'/'.join(map(str, error.absolute_path)) or '<root>'}: {error.message}"
            for error in errors
        )
        return result, "Schema validation failed: " + message, usage_tokens
    # Ensure one evidence record per extracted skill (semantic pairing check).
    evidence_skills = [item["skill"] for item in result["skill_evidence"]]
    missing_evidence = [skill for skill in result["skills"] if skill not in evidence_skills]
    if missing_evidence:
        return result, "Missing skill_evidence for: " + ", ".join(missing_evidence), usage_tokens
    return result, None, usage_tokens
