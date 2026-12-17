"""Independent release acceptance: no imports from the coordinate generator.
Run from an actual checkout with --git, or against connector-verified copied source.
"""
import argparse
import ast
from collections import Counter, defaultdict, deque
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("project", type=Path)
parser.add_argument("--git", action="store_true", help="Require exact tracked tree at release pin and current HEAD")
args = parser.parse_args()
root = args.project.resolve()
inv = json.loads((HERE / "pinned-inventory.json").read_text())
def embedded(name):
    return json.loads((HERE / name).read_text().split("=", 1)[1].strip().removesuffix(";"))
source, data = embedded("source-01.js"), embedded("project-data.js")
dep = json.loads((HERE / "dependency-audit.json").read_text())
audit = dep["audit"]
assert data["revision"] == dep["revision"] == inv["revision"]
def blob(path):
    b = path.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode() + b).hexdigest()
tracked = {f["path"]: f["sha"] for f in inv["files"]}
assert len(tracked) == len(inv["files"])
if args.git:
    gitroot = HERE.parent
    def tree(commit):
        output = subprocess.check_output(["git", "-C", str(gitroot), "ls-tree", "-r", "-z", commit, "--", "text-to-sql-agent/project/"])
        entries = {}
        for entry in output.split(b"\0"):
            if entry:
                meta, name = entry.split(b"\t", 1)
                mode, typ, sha = meta.decode().split()
                assert typ == "blob"
                entries[name.decode().removeprefix("text-to-sql-agent/project/")] = sha
        return entries
    assert tree(inv["revision"]) == tree("HEAD") == tracked
    print("PASS independent Git tree verification (pinned revision and HEAD)")
else:
    print("Copied checkout: Git tree verification must be checked by connector or --git in CI.")
for f in inv["files"]:
    assert blob(root / f["path"]) == f["sha"] and (root / f["path"]).stat().st_size == f["size"]
assert set(tracked) == set(source) | set(audit["excluded"])
assert not set(source) & set(audit["excluded"])
assert set(source) == set(data["manifest"])
# Reparse all included Python independently. Every top-level function, class
# header and direct class method must start in an appropriate actual block.
all_ids = {}
domain_counts = Counter()
primary = Counter()
line_count = nonblank = functions = classes = python_files = 0
for path, src in source.items():
    b = (root / path).read_bytes()
    assert b == src["text"].encode()
    lines = src["text"].splitlines()
    line_count += len(lines)
    nonblank += sum(bool(l.strip()) for l in lines)
    manifest = data["manifest"][path]
    primary[manifest["primary"]] += 1
    actual_ranges = manifest["blocks"]
    covered = [0] * len(lines)
    for blk in actual_ranges:
        a, z = blk["start"], blk["end"]
        assert 1 <= a <= z <= len(lines)
        bid = f"{path}#L{a}-L{z}"
        assert bid not in all_ids
        all_ids[bid] = blk
        domain_counts[blk["domain"]] += 1
        for n in range(a - 1, z):
            covered[n] += 1
    assert all(c == 1 for c in covered), path
    if path.endswith(".py"):
        python_files += 1
        module = ast.parse(b, filename=path)
        def align(node, name, match_end):
            start = min([node.lineno] + [d.lineno for d in node.decorator_list])
            candidates = [bl for bl in actual_ranges if bl["start"] <= start <= bl["end"] and bl["name"] == name]
            assert len(candidates) == 1, (path, name, start)
            if match_end:
                assert candidates[0]["end"] >= node.end_lineno, (path, name)
        for node in module.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                functions += 1
                align(node, node.name, True)
            elif isinstance(node, ast.ClassDef):
                classes += 1
                align(node, node.name, False)
                for child in node.body:
                    if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        functions += 1
                        align(child, node.name + "." + child.name, True)
assert line_count == audit["sourceLines"] and nonblank == audit["sourceNonblank"] == audit["coveredNonblank"]
assert len(all_ids) == audit["blocks"] and len(primary) <= len(domain_counts) == audit["domains"]
assert sum(primary.values()) == audit["files"]
assert all(domain_counts[k] == v["blocks"] and primary[k] == v["primary"] for k, v in audit["counts"].items())
events = data["events"]
assert len(events) == len(set(events)) == len(source) + len(all_ids) == audit["steps"]
pos = {e: j for j, e in enumerate(events)}
for p in source:
    created = pos["file:" + p]
    assert created + 1 == min(pos[k] for k in all_ids if k.startswith(p + "#L"))
# Independent topological test using precedence pairs (static consumer->producer).
adj, indegree = defaultdict(set), Counter({key: 0 for key in all_ids})
def add(before, after):
    assert before in all_ids and after in all_ids and pos[before] < pos[after], (before, after)
    if after not in adj[before]:
        adj[before].add(after)
        indegree[after] += 1
for edge in data["edges"]:
    add(edge["to"], edge["from"])
for c in dep["constraints"]:
    add(c["before"], c["after"])
q = deque(k for k, n in indegree.items() if n == 0)
seen = 0
while q:
    k = q.popleft()
    seen += 1
    for n in adj[k]:
        indegree[n] -= 1
        if indegree[n] == 0:
            q.append(n)
assert seen == len(all_ids) and not audit["cycles"]
# Inspect the actual guarded graph's source registration, not a replay fixture.
tree = ast.parse((root / "agent_graph.py").read_text())
builder = next(n for n in tree.body if getattr(n, "name", None) == "build_agent_graph")
routes = {}
for n in ast.walk(builder):
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "add_conditional_edges":
        start = ast.literal_eval(n.args[0])
        routes[start] = {ast.literal_eval(k): v.id if isinstance(v, ast.Name) else ast.literal_eval(v) for k, v in zip(n.args[2].keys, n.args[2].values)}
assert routes["generate"] == {"validate": "validate", "end": "END"}
assert routes["validate"] == {"execute": "execute", "retry": "generate", "end": "END"}
assert routes["execute"] == {"retry": "generate", "end": "END"}
print(f"PASS independent source review: {len(tracked)} blobs; {python_files} Python ASTs; {functions} functions/methods; {classes} classes; {line_count} physical lines; {nonblank} nonblank; {len(all_ids)} blocks")
print(f"PASS independent graph review: {len(data['edges'])} directed edges, {len(dep['constraints'])} hard prerequisites, {seen} topologically visited blocks, no cycles; guarded execution reached only from validate")
print(f"PASS domain and file counts: {len(domain_counts)} domains, {len(source)} indexed files, {len(audit['excluded'])} excluded; {len(events)} steps; {len(audit['unresolvedReferences'])} explicitly unresolved external/dynamic references")
