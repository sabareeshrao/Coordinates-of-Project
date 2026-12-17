"""Validate a human-completed worksheet and compare with independent judge scores."""
import argparse
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from technical_writer.calibration import CalibrationWorksheet,read_human_labels,calibrate
from technical_writer.judge import JudgeRating


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--worksheet",type=Path,default=ROOT/"results/batch05-worksheet.json")
    p.add_argument("--labels",type=Path,default=ROOT/"results/batch05-human-labels-template.json")
    p.add_argument("--ratings",type=Path,default=ROOT/"results/batch05-judge-primary.jsonl",
                   help="JSONL of JudgeRecord or JudgeRating; primary probe contains all drafts, worksheet subset selected by case ID.")
    args=p.parse_args()
    worksheet=CalibrationWorksheet.model_validate_json(args.worksheet.read_bytes())
    labels=read_human_labels(args.labels,worksheet)
    ids={c.case_id for c in worksheet.cases}
    ratings=[]
    if args.ratings.stat().st_size>5_000_000:raise ValueError("rating file too large")
    for line in args.ratings.read_text().splitlines():
        raw=json.loads(line);r=JudgeRating.model_validate(raw.get("rating",raw))
        if r.case_id in ids:ratings.append(r)
    print(calibrate(worksheet,labels,tuple(ratings)).model_dump_json(indent=2))


if __name__=="__main__":main()
