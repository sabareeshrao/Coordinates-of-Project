"""Independent pinned Git and AST range audit. Does not import the generator."""
import ast
import collections
import gzip
import hashlib
import json
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
REPO=HERE.parent
def git(*args):return subprocess.check_output(["git","-C",str(REPO),*args])
def get(name):return json.loads((HERE/name).read_text())
inventory=get("pinned-inventory.json")
assets=get("assets.json")
data=json.loads((HERE/"project-data.js").read_text().splitlines()[0].removeprefix("window.WRITER_DATA=").removesuffix(";"))
manifest={};source={};edges=[]
for name in assets["scripts"]:
 text=(HERE/name).read_text()
 if name.startswith("manifest-"):manifest.update(json.loads(text.removeprefix("Object.assign(window.WRITER_DATA.manifest,").removesuffix(");\n")))
 if name.startswith("source-"):source.update(json.loads(text.removeprefix("Object.assign(window.WRITER_SOURCE_PARTS,").removesuffix(");\n")))
 if name.startswith("edges-"):edges.extend(json.loads(text.removeprefix("window.WRITER_DATA.edges.push(...").removesuffix(");\n")))
dep=json.loads(gzip.decompress((HERE/"dependency-audit.json.gz").read_bytes()))
pin=data["revision"];assert pin==inventory["revision"]==dep["revision"]==assets["revision"]
actual={}
for raw in git("ls-tree","-rl","-z",pin,"self-critiquing-writer/",inventory["workflowPath"]).split(b"\0"):
 if raw:
  meta,p=raw.decode().split("\t");mode,kind,sha,size=meta.split()
  actual[p]=(mode,sha,int(size))
assert len(actual)==len(inventory["files"])
positions={e:i+1 for i,e in enumerate(data["events"])}
blocks={};lineids={};units=0;pyfiles=0
for row in inventory["files"]:
 p=row["path"];raw=git("cat-file","blob",row["sha"])
 assert actual[row["gitPath"]]==(row["mode"],row["sha"],row["size"])
 assert hashlib.sha256(raw).hexdigest()==row["sha256"]
 if row["status"]!="included":
  assert row["reason"] and p not in manifest and p not in source;continue
 assert raw==source[p]["text"].encode() and row["sha"]==source[p]["sha"]==manifest[p]["sha"]
 assert manifest[p]["gitPath"]==row["gitPath"]
 ls=raw.decode().splitlines();ranges=manifest[p]["blocks"];end=0
 for b in ranges:
  assert b["start"]==end+1 and b["end"]>=b["start"] and b["end"]<=len(ls)
  bid=f"{p}#L{b['start']}-L{b['end']}";assert bid in positions and bid not in blocks
  assert any(x.strip() for x in ls[b["start"]-1:b["end"]]);blocks[bid]=b
  for n in range(b["start"],b["end"]+1):lineids[p,n]=bid
  end=b["end"]
 assert end==len(ls)
 assert positions["file:"+p]+1==min(positions[f"{p}#L{b['start']}-L{b['end']}"] for b in ranges)
 if not p.endswith(".py"):continue
 pyfiles+=1
 tree=ast.parse(raw,filename=p)
 def first(n):return min([n.lineno]+[d.lineno for d in getattr(n,"decorator_list",[])])
 def whole(n):
  global units
  a,z=first(n),n.end_lineno
  assert lineids[p,a]==lineids[p,z],(p,type(n).__name__,a,z)
  units+=1
 def body(nodes):
  for n in nodes:
   if isinstance(n,ast.ClassDef):
    a=first(n);header=lineids[p,a]
    assert lineids[p,n.lineno]==header and blocks[header]["kind"]=="type",(p,n.name)
    body(n.body)
   else:whole(n)
 body(tree.body)
# Actual source evidence matches exact line; all pairs have resolved endpoints.
for e in edges:
 a,b=e["from"],e["to"];assert a in blocks and b in blocks and a!=b
 assert lineids[e["evidencePath"],e["evidenceLine"]]==a
 text=source[e["evidencePath"]]["text"].splitlines()[e["evidenceLine"]-1]
 assert e["evidence"]==f"{e['evidencePath']}:{e['evidenceLine']} "+" ".join(text.split())[:190]
for req in dep["constraints"]:assert positions[req["before"]]<positions[req["after"]]
for item in dep["artifactRelations"]:
 assert item["path"] in dep["audit"]["excluded"]
 for role in ("producer","consumer"):
  p=item[role].rsplit("#L",1)[0];n=item[role+"Line"]
  assert source[p]["text"].splitlines()[n-1]==item[role+"Evidence"]
  assert lineids[p,n]==item[role]
 assert positions[item["producer"]]<positions[item["consumer"]]
for item in dep["workflowTargets"]:
 assert source[inventory["workflowPath"]]["text"].splitlines()[item["line"]-1]==item["source"]
 assert positions[item["target"]]<positions[lineids[inventory["workflowPath"],item["line"]]]
# Independently recompute SCCs of the combined directed learning graph (Kosaraju).
g={b:set() for b in blocks};r={b:set() for b in blocks}
for req in dep["constraints"]:g[req["before"]].add(req["after"])
for e in edges:
 a,b=(e["from"],e["to"]) if e["learningDirection"]=="source-before-target" else (e["to"],e["from"])
 g[a].add(b)
for a,bs in g.items():
 for b in bs:r[b].add(a)
seen=set();order=[]
for start in g:
 if start in seen:continue
 stack=[(start,False)]
 while stack:
  n,exiting=stack.pop()
  if exiting:order.append(n);continue
  if n in seen:continue
  seen.add(n);stack.append((n,True));stack.extend((v,False) for v in g[n] if v not in seen)
seen=set();groups=[]
for start in reversed(order):
 if start in seen:continue
 stack=[start];members=[]
 while stack:
  n=stack.pop()
  if n in seen:continue
  seen.add(n);members.append(n);stack.extend(r[n]-seen)
 if len(members)>1:groups.append(sorted(members))
assert sorted(groups)==sorted(dep["cycles"])
history=get("authored-history.json")
for c in history["commits"]:
 actual=git("diff-tree","--root","--no-commit-id","--name-status","-r",c["commit"],"--","self-critiquing-writer/",inventory["workflowPath"]).decode().splitlines()
 assert actual==c["paths"]
 meta=git("show","-s","--format=%H%x00%aI%x00%cI%x00%an%x00%s",c["commit"]).decode().rstrip("\n").split("\0")
 assert meta==[c["commit"],c["authored"],c["committed"],c["author"],c["message"]]
print(json.dumps({"status":"passed","pinned_files":len(inventory["files"]),"indexed_files":len(manifest),"python_files":pyfiles,"ast_units_checked":units,"coordinates":len(blocks),"events":len(positions),"edges":len(edges),"hard_constraints":len(dep["constraints"]),"sccs":len(groups),"workflow_targets":len(dep["workflowTargets"]),"artifact_pairs":len(dep["artifactRelations"]),"actual_commits":len(history["commits"])},indent=2))
