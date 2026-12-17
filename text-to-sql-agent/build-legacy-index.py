"""Reconstruct preview history index from actual pinned Git versions.
Usage: python build-legacy-index.py /path/to/repository /path/to/output.json
Optional: --from-dir /path/containing/batch3-preview1.js, batch4-preview1.js and batch6-1e7dbec1f3a8.js
for verified downloaded blob bytes when no local Git clone is available.
"""
import argparse
import hashlib
import json
import pathlib
import subprocess

RELEASES = [
    ("1", "batch3-preview1", "7a75ce9651d1d1fb3aa7e604a47117d4ec8da1f7", "cec1c875bb0ba13c28d2f5462ec58553db8e11ff"),
    ("2", "batch4-preview1", "9a0701c5b93851bdf31df4a433a7e1800e2bf11d", "685ed174d5ee7252fe68d31b54a8477b5ed9546d"),
    ("3", "batch6-1e7dbec1f3a8", "161426dfaa1aaa03d227c8c7c7d041c332361ca2", "c7fca7957fd54de2d4aa304fffe8f34f1bf42d57"),
    ("4", "batch6-grouped-1e7dbec1f3a8", "5ef1f20e9e1caf4a1418fc056c8b0f5ea7efb446", "7c528b96150047a5cb3d92b5babc3fa75f8fa7cf"),
]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("repository",type=pathlib.Path)
parser.add_argument("output",type=pathlib.Path)
parser.add_argument("--from-dir",type=pathlib.Path)
a=parser.parse_args()
out={}
for key,tag,commit,digest in RELEASES:
    b=(a.from_dir/(tag+".js")).read_bytes() if a.from_dir else subprocess.check_output(["git","-C",str(a.repository),"show",commit+":text-to-sql-agent/project-data.js"])
    actual=hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
    if actual!=digest:raise ValueError(f"Preview data blob mismatch: {tag}")
    data=json.loads(b.decode("utf-8").split("=",1)[1].rstrip().removesuffix(";"))
    out[key]={"tag":tag,"releaseCommit":commit,"sourceRevision":data["revision"],"originalReplayVersion":data["replayVersion"],"dataBlob":digest,"events":data["events"],
              "blocks":{p:[{k:x[k] for k in ("start","end","name","kind","domain")} for x in f["blocks"]] for p,f in data["manifest"].items()},
              "primary":{p:f["primary"] for p,f in data["manifest"].items()}}
a.output.write_text(json.dumps(out,ensure_ascii=False,separators=(",",":"))+"\n")
print("Verified prior release data blobs and regenerated all exact prior-prefix inventories.")
