"""Versioned authored annotations; no extraction/model output informs the labels."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
# Reviewed against the exact authored corpus lines. Dates below are explicit canonical
# labels chosen separately from the runtime date parser; never infer missing month/day.
# Role tuple: exact title, company, exact start/end source text, canonical date labels.
CASES={
 "R001":(["Python","FastAPI","SQL","Git"],[("Backend Developer","Fictional Studio 01","03/2021","11/2025","2021-03","2025-11")]),
 "R002":(["SQL","pandas","Excel","Tableau"],[("Data Analyst","Fictional Studio 02","2020","2022","2020","2022")]),
 "R003":(["JavaScript","React","CSS","Git"],[("Frontend Engineer","Fictional Studio 03","2022-04-15","2024-10-03","2022-04-15","2024-10-03")]),
 "R004":(["Docker","Kubernetes","Python","Linux"],[("Platform Engineer","Fictional Studio 04","Sep 2019","current","2019-09","ongoing")]),
 "R005":(["Python","pytest","Git","SQL"],[("QA Engineer","Fictional Studio 05","2023","not stated","2023",None)]),
 "R007":(["Python","FastAPI","SQL","Git"],[("Backend Developer","Fictional Studio 07","2020","2022","2020","2022")]),
 "R008":(["SQL","pandas","Excel","Tableau"],[("Data Analyst","Fictional Studio 08","2022-04-15","2024-10-03","2022-04-15","2024-10-03"),("Training Project Contributor","Fictional Lab","Jan 2022","Dec 2023","2022-01","2023-12")]),
 "R009":(["JavaScript","React","CSS","Git"],[("Frontend Engineer","Fictional Studio 09","Sep 2019","current","2019-09","ongoing")]),
 "R010":(["Docker","Kubernetes","Python","Linux"],[("Platform Engineer","Fictional Studio 10","2023","not stated","2023",None)]),
 "R013":(["Python","FastAPI","SQL","Git"],[("Backend Developer","Fictional Studio 13","2022-04-15","2024-10-03","2022-04-15","2024-10-03")]),
 "R019":(["Python","FastAPI","SQL","Git"],[("Backend Developer","Fictional Studio 19","Sep 2019","current","2019-09","ongoing")]),
 "R020":(["SQL","pandas","Excel","Tableau"],[("Data Analyst","Fictional Studio 20","2023","not stated","2023",None),("Training Project Contributor","Fictional Lab","Jan 2022","Dec 2023","2022-01","2023-12")]),
 "R025":(["Python","FastAPI","SQL","Git"],[("Backend Developer","Fictional Studio 25","2023","not stated","2023",None)]),
 "R027":(None,None),
 "R030":(None,None),
}

def span(text,start,value):
    end=start+len(value)
    assert text[start:end]==value and value
    return {"quote":value,"start":start,"end":end}

def label(value,proof):
    precision=None if value is None or value=="ongoing" else {4:"year",7:"month",10:"day"}[len(value)]
    return {"value":value,"precision":precision,"evidence":proof}

def build():
    corpus_bytes=(ROOT/"fixtures/corpus.json").read_bytes()
    corpus=json.loads(corpus_bytes)
    manifest=json.loads((ROOT/"evals/fixture_manifest.json").read_text())
    assert hashlib.sha256(corpus_bytes).hexdigest()==manifest["source_sha256"]
    sources={r["id"]:r for r in corpus["resumes"]}
    hashes={r["id"]:r for r in manifest["files"]}
    records=[]
    for id,(skills,roles) in CASES.items():
        source=sources[id]
        assert source["synthetic"] is True
        text="\n".join(source["known_text"])
        result={"id":id,"format":source["format"],"layout":source["layout"],
                "file":hashes[id]["file"],"file_sha256":hashes[id]["sha256"],
                "authored_text_sha256":hashlib.sha256(text.encode()).hexdigest(),
                "skills":None,"roles":None,"unknown_evidence":None}
        if skills is None:
            assert roles is None and source["layout"] in {"image-only","sparse"}
            result["unknown_evidence"]=span(text,text.index("\n")+1,text.splitlines()[1])
        else:
            skill_line="SKILLS: "+", ".join(skills)
            offset=text.index(skill_line)+len("SKILLS: ")
            result["skills"]=[]
            for s in skills:
                result["skills"].append({"value":s,"evidence":span(text,offset,s)})
                offset+=len(s)+2
            result["roles"]=[]
            for title,company,start,end,canonical_start,canonical_end in roles:
                line=f"{title} | {company} | {start} - {end}"
                a=text.index(line)
                b=a+len(title)+3;c=b+len(company)+3;d=c+len(start)+3
                result["roles"].append({"title":{"value":title,"evidence":span(text,a,title)},
                    "company":{"value":company,"evidence":span(text,b,company)},
                    "start":label(canonical_start,span(text,c,start)),
                    "end":label(canonical_end,span(text,d,end)),
                    "end_status":"ongoing" if canonical_end=="ongoing" else "unknown" if canonical_end is None else "ended",
                    "role_evidence":span(text,a,line)})
        records.append(result)
    return {"version":"day05-gold-v1","source_revision":"9eae5efb8540a5b2eec62da2957cb795f2289c94",
            "corpus_sha256":manifest["source_sha256"],"annotation_provenance":
            "Assistant-authored fixed labels and source-line review against authored fictional corpus; verified exact text spans and fixture hashes by code. No independent human annotator or blind evaluation.",
            "as_of":"2026-12-16","evidence_offsets":"Unicode code points [start,end) in joined authored known_text (including layout-excluded cases), not PDF parser offsets",
            "unknown_rule":"null means not stated; ongoing is explicit current/Present, not invented end date; no unknown-to-zero",
            "records":records}

def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    data=json.dumps(build(),indent=2)+"\n";path=ROOT/"evals/gold_v1.json"
    if a.check: assert path.read_text()==data
    else: path.write_text(data)
    print(f"Gold v1: {len(CASES)} synthetic resumes; exact authored evidence checked.")
if __name__=="__main__":main()
