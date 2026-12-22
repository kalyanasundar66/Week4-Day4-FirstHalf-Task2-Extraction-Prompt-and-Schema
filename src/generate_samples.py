"""Generate eight fictional resume fixtures (four TXT and four PDF)."""
from pathlib import Path
import pymupdf as fitz
from src.config import RESUMES_DIR

SAMPLES = [
("resume_01.txt", """MAYA SHAH
Professional Summary
Data analyst with 3 years of experience building dashboards and reporting workflows.
Skills: Python, SQL, Power BI, Excel, pandas.
Experience
Data Analyst, Northstar Retail, 2022-2025. Built weekly sales dashboards and automated SQL reports.
Education
B.Sc. Statistics, City University, 2021.
"""),
("resume_02.pdf", """ARJUN MENON
Software Engineer
5 years of experience developing backend services.
Skills: Python, Java, FastAPI, PostgreSQL, Docker, AWS.
Experience: Software Engineer at BluePeak Systems (2021-2026). Designed REST APIs and maintained deployment pipelines.
Education: B.Tech Computer Science, Lakeside Institute of Technology, 2020.
"""),
("resume_03.txt", """PRIYA NAIR
HR Operations Coordinator
Experience: 2 years in recruitment coordination and employee onboarding.
Skills: Applicant tracking systems, Excel, interview scheduling, onboarding documentation.
Education: MBA Human Resources, South Valley Business School, 2023; B.Com, South Valley College, 2021.
"""),
("resume_04.pdf", """DANIEL JOSEPH
Junior Accountant
Skills: Accounts payable, bank reconciliation, Tally, Excel.
Worked as Accounts Assistant at Greenfield Services from 2023 to present.
Education: B.Com, Central College.
"""),
("resume_05.txt", """FATIMA KHAN
Marketing Specialist
4 years of experience in digital marketing and campaign reporting.
Skills: SEO, Google Analytics, email marketing, content strategy, Canva.
Achievements: Increased organic website sessions by 25% during a documented campaign.
Education: BA English, River University, 2020.
"""),
("resume_06.pdf", """ROHAN IYER
Network Support Technician
Skills: TCP/IP, LAN/WAN troubleshooting, Windows Server, Linux.
Experience: Network Support Technician, Orbit IT, 2020-2024.
Education: Diploma in Computer Networking, Metro Technical College, 2019.
"""),
("resume_07.txt", """ANITA RAO
Project Coordinator
Experience: Coordinated cross-functional project schedules, status reporting, and vendor communication.
Skills: Jira, Agile project coordination, MS Excel, stakeholder reporting.
Education: BBA, East Coast University, 2018.
"""),
("resume_08.pdf", """KARTHIK REDDY
Machine Learning Intern
Skills: Python, scikit-learn, NumPy, model evaluation, data preprocessing.
Projects: Trained classification models and evaluated precision, recall, and F1-score on public datasets.
Education: M.Sc. Data Science, Hillview University, 2025; B.Sc. Mathematics, Hillview University, 2023.
"""),
]

def main():
    RESUMES_DIR.mkdir(parents=True, exist_ok=True)
    for filename, content in SAMPLES:
        path = RESUMES_DIR / filename
        if path.exists():
            print(f"Skipped existing: {path.name}")
            continue
        if path.suffix == ".pdf":
            doc = fitz.open()
            page = doc.new_page()
            page.insert_textbox(fitz.Rect(55, 55, 540, 760), content, fontsize=11)
            doc.save(path)
            doc.close()
        else:
            path.write_text(content, encoding="utf-8")
        print(f"Created: {path.name}")
    print(f"\nSample count: {len(list(RESUMES_DIR.glob('resume_*')))}")

if __name__ == "__main__":
    main()
