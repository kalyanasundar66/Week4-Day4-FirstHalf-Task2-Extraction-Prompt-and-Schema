"""Project configuration loaded from environment variables."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
SCHEMA_PATH = ROOT / "schemas" / "resume_schema.json"
PROMPT_PATH = ROOT / "prompts" / "system_prompt_v1.txt"
RESUMES_DIR = ROOT / "data" / "resumes"
OUTPUT_DIR = ROOT / "outputs"
