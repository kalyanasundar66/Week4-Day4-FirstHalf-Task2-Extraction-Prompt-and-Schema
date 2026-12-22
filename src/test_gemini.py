from pathlib import Path

from src.resume_reader import read_resume
from src.extractor import extract_resume

def main():
    resume_path = Path("data/resumes/resume_01.txt")

    print("Testing Gemini Resume Extraction")
    print("=" * 45)

    resume_text, error = read_resume(resume_path)

    if error:
        print("Resume reading error:", error)
        return

    print("Resume:", resume_path.name)
    print("Characters:", len(resume_text))

    result, error, tokens = extract_resume(resume_text)

    if error:
        print("Extraction error:", error)
        return

    print("\nGemini extraction successful!")
    print("API tokens:", tokens)
    print("\nExtracted JSON:")
    import json
    print(json.dumps(result, indent=4, ensure_ascii=False))

if __name__ == "__main__":
    main()