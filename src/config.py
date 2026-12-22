"""Project configuration loaded from environment variables."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()
SCHEMA_PATH = ROOT / "schemas" / "resume_schema.json"
PROMPT_PATH = ROOT / "prompts" / "system_prompt_v1.txt"
RESUMES_DIR = ROOT / "data" / "resumes"
OUTPUT_DIR = ROOT / "outputs"
