"""Plan or explicitly opt in to three original, parse-only baseline trials.

Never load real resumes. No fit recommendation endpoint is used.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from batch_pipeline import read_local

from verify_baseline import verify

ROOT = Path(__file__).resolve().parent
CASES = ("R001", "R003", "R005")
WORKER = """
import json, sys
from agent import parse_resume, read_resume_text
profile = parse_resume(read_resume_text(sys.argv[1]))
# Only keep professional synthetic output; the original may return contact fields.
allowed = ('summary', 'current_title', 'years_experience', 'skills', 'experience', 'education', 'certifications')
print(json.dumps({k: profile[k] for k in allowed if k in profile}))
"""

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", action="store_true", help="Opt into provider requests on only three synthetic PDF fixtures.")
    options = parser.parse_args()
    verify()
    if not options.run:
        print("Planned original parse-only baseline:", ", ".join(CASES))
        return 0
    if not os.environ.get("OPENAI_API_KEY"):
        print("Baseline Pending: 0/3 live trials. OPENAI_API_KEY is not set in the process environment.")
        return 2
    python = ROOT / "baseline/.venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.is_file():
        print("Baseline Pending: isolated baseline Python is not installed.")
        return 2
    env = dict(os.environ, LANGSMITH_TRACING="false", LANGCHAIN_TRACING_V2="false",
               LANGCHAIN_TRACING="false", LANGSMITH_TRACING_V2="false",
               OPENAI_BASE_URL="https://api.openai.com/v1", OPENAI_API_BASE="https://api.openai.com/v1",
               PYTHON_DOTENV_DISABLED="1")
    results = []
    manifest = json.loads((ROOT / "evals/fixture_manifest.json").read_text())
    for case in CASES:
        path = ROOT / "fixtures/generated" / f"{case}.pdf"
        if not path.is_file():
            print("Baseline Pending: generate the synthetic fixtures first.")
            return 2
        # Check exact generated hash, so a private file cannot silently replace a fixture.
        import hashlib
        item = next(i for i in manifest["files"] if i["id"] == case)
        document = read_local(path)
        if document.input_flag or hashlib.sha256(document.data).hexdigest() != item["sha256"]:
            print("Baseline Pending: synthetic fixture integrity mismatch.")
            return 2
        try:
            # The original parser opens an isolated copy of the exact verified bytes.
            # Never re-open a mutable fixture path after checking its digest.
            with TemporaryDirectory() as folder:
                verified_path = Path(folder) / "synthetic.pdf"
                verified_path.write_bytes(document.data)
                p = subprocess.run([str(python), "-c", WORKER, str(verified_path)], cwd=ROOT / "baseline", env=env,
                                   capture_output=True, text=True, timeout=120, check=False)
            if p.returncode:
                results.append({"id":case,"status":"provider_or_parser_failure"})
            else:
                result = json.loads(p.stdout)
                results.append({"id":case,"status":"parsed","professional_fields":result})
        except (subprocess.TimeoutExpired, ValueError):
            results.append({"id":case,"status":"timeout_or_invalid_output"})
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    (out / "baseline-live.json").write_text(json.dumps({"scope":"synthetic parse-only","source_revision":
        "e48f78ccf182746d4f01e2093fe2ccd884269656","model":"gpt-4o-mini","trials":results}, indent=2) + "\n")
    print("Live baseline result statuses:", ", ".join(f"{r['id']}:{r['status']}" for r in results))
    return 0 if all(r["status"] == "parsed" for r in results) else 1

if __name__ == "__main__":
    sys.exit(main())
