"""Execute unchanged upstream baseline in a separate Python environment."""
import argparse
import json
from pathlib import Path
import subprocess
import time
from dataset import load_questions


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--python",required=True)
    parser.add_argument("--out",default="results/baseline.json")
    args=parser.parse_args()
    root=Path(__file__).resolve().parent
    rows=load_questions(root/"evals/qa.jsonl")
    selected=[q for q in rows if q.type=="answerable" and q.file=="NIST.AI.100-1.pdf"][:5]
    result=[]
    for q in selected:
        start=time.perf_counter()
        proc=subprocess.run([str(Path(args.python).resolve()),"agent.py","--pdf",str(root/"data"/q.file),"--question",q.question],cwd=root/"baseline",capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=180)
        result.append({"id":q.id,"question":q.question,"returncode":proc.returncode,"answer_stdout":proc.stdout if proc.returncode==0 else None,"latency_ms":(time.perf_counter()-start)*1000})
    out=Path(args.out)
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
