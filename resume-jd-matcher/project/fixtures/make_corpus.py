"""Author stable, entirely fictional test content without external data or randomness."""
import json
from pathlib import Path

OUT = Path(__file__).with_name("corpus.json")
TRACKS = [
    ("Backend Developer", ["Python", "FastAPI", "SQL", "Git"], "Built a synthetic task API and wrote unit tests."),
    ("Data Analyst", ["SQL", "pandas", "Excel", "Tableau"], "Created synthetic sales summaries from generated rows."),
    ("Frontend Engineer", ["JavaScript", "React", "CSS", "Git"], "Implemented a fictional accessible dashboard."),
    ("Platform Engineer", ["Docker", "Kubernetes", "Python", "Linux"], "Configured a local container demonstration."),
    ("QA Engineer", ["Python", "pytest", "Git", "SQL"], "Tested a fictional inventory service."),
    ("Data Engineer", ["Python", "Airflow", "Spark", "SQL"], "Scheduled sample ETL jobs with generated data."),
]
DATE_PAIRS = [
    ("Jan 2024", "Present", "ongoing"),
    ("03/2021", "11/2025", "ended"),
    ("2020", "2022", "ended"),
    ("2022-04-15", "2024-10-03", "ended"),
    ("Sep 2019", "current", "ongoing"),
    ("2023", "not stated", "unknown"),
]

def build() -> dict:
    resumes = []
    for i in range(1, 31):
        doc_id = f"R{i:03d}"
        title, skills, bullet = TRACKS[(i - 1) % len(TRACKS)]
        start, end, status = DATE_PAIRS[((i - 1) // 6 + i) % len(DATE_PAIRS)]
        if i <= 6:
            level = "entry"
        elif i <= 18:
            level = "mid"
        else:
            level = "senior"
        company = f"Fictional Studio {i:02d}"
        fmt = "pdf" if i % 2 else "docx"
        layout = "plain"
        if i in {9, 15, 21}:
            layout = "two-column"
        if i in {10, 16, 22}:
            layout = "table"
        if i == 27:
            layout = "image-only"
        if i == 29:
            layout = "sparse"
        if i == 30:
            layout = "sparse"
        role = f"{title} | {company} | {start} - {end}"
        lines = [
            f"SYNTHETIC RESUME {doc_id}",
            f"PROFILE: {level.title()} {title}",
            f"SKILLS: {', '.join(skills)}",
            "EXPERIENCE",
            role,
            f"- {bullet}",
            f"- Used {skills[0]} in a fictional training project.",
        ]
        overlap = i in {8, 14, 20, 26, 28}
        if overlap:
            overlap_dates = {26: "Jan 2024 - Dec 2025", 28: "Jan 2021 - Dec 2021"}.get(i, "Jan 2022 - Dec 2023")
            lines += [f"Training Project Contributor | Fictional Lab | {overlap_dates}",
                      "- Built a synthetic prototype."]
        if i % 4 == 0:
            lines += ["EDUCATION: Fictional Diploma in Computing"]
        if i % 5 == 0:
            lines += ["CERTIFICATION: Synthetic Training Completion"]
        if layout == "image-only":
            lines = [f"SYNTHETIC IMAGE ONLY {doc_id}", "Fictional exercise without a PDF text layer."]
        elif layout == "sparse":
            lines = [f"SYNTHETIC RESUME {doc_id}", "Experience and skills not stated."]
        resumes.append({
            "id": doc_id, "format": fmt, "layout": layout, "experience_level": level,
            "synthetic": True, "expected_outcome": "flag_image_only" if layout == "image-only" else
                "flag_sparse" if layout == "sparse" else "text_present",
            "known_text": lines, "expected_text_tokens": [] if layout == "image-only" else [lines[0], lines[-1]],
            "source_notes": {"overlap_case": overlap and layout not in {"sparse", "image-only"},
                             "start_text": start if layout not in {"sparse", "image-only"} else None,
                             "end_text": end if layout not in {"sparse", "image-only"} else None,
                             "end_status": status if layout not in {"sparse", "image-only"} else "unknown"},
        })
    jds = [
        {"id":"JD001","synthetic":True,"format":"txt","known_text":[
            "SYNTHETIC JD JD001","Backend Developer","Must have: Python; SQL; FastAPI.",
            "Nice to have: Docker; Git.","Minimum relevant experience: 2 years.",
            "Responsibilities: Build APIs; write tests."]},
        {"id":"JD002","synthetic":True,"format":"txt","known_text":[
            "SYNTHETIC JD JD002","Data Analyst","Must have: SQL; pandas.",
            "Nice to have: Tableau.","Minimum relevant experience: not stated.",
            "Responsibilities: Analyze fictional data; explain findings."]},
    ]
    return {"schema_version":1,"provenance":"Hand-authored templates; stable IDs; all organizations, projects and documents fictional; no real personal data.",
            "resumes":resumes,"job_descriptions":jds}

if __name__ == "__main__":
    OUT.write_text(json.dumps(build(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
