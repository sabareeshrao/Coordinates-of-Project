"""Build Day 05's exact pinned, non-overlapping educational source replay.
Usage: python generate-data.py [output-directory]
Requires Git history through PIN; standard library only, never executes app code.
"""
import ast
import bisect
import collections as C
import hashlib
import heapq
import html
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import math

HERE=pathlib.Path(__file__).resolve().parent
REPO=HERE.parent
OUT=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HERE
OUT.mkdir(parents=True,exist_ok=True)
PIN="93bb2051a8179c88b2d9225b48d53bf87d6bafc5"
V1_PIN="2e2845e5e8ee7a1501c55d9598a6f1d63e478e0a"
V1_IDE="24e9bf01626293d4e87039ab693974eacea878a8"
PREFIX="resume-jd-matcher/project/"
spec=importlib.util.spec_from_file_location("domain_spec",HERE/"domain-spec.py")
ds=importlib.util.module_from_spec(spec);spec.loader.exec_module(ds)
def git(*args): return subprocess.check_output(["git","-C",str(REPO),*args])
def compact(x): return json.dumps(x,ensure_ascii=False,separators=(",",":"))
def write(n,x): (OUT/n).write_text(x,encoding="utf-8")
def jwrite(n,x): write(n,compact(x)+"\n")
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def sha(b): return hashlib.sha256(b).hexdigest()

inventory=[];raws={};source={};excluded={};unreadable={}
for row in git("ls-tree","-rl","-z",PIN,PREFIX).split(b"\0"):
 if not row: continue
 meta,path=row.decode().split("\t",1);mode,typ,h,size=meta.split();p=path.removeprefix(PREFIX)
 raw=git("cat-file","blob",h);assert blob(raw)==h and len(raw)==int(size)
 reason=("Immutable upstream archive; inspect separately at the pinned Git path." if p.startswith("baseline/") else
  "Generated resolver lock (76 packages); exact Git blob available at pinned path; pyproject and resolved original dependencies indexed." if p=="uv.lock" else None)
 row={"path":p,"sha":h,"sha256":sha(raw),"size":int(size),"mode":mode}
 if reason: excluded[p]=reason;row.update(status="excluded",reason=reason)
 else:
  if p not in ds.FILES: raise ValueError("unreviewed included path "+p)
  try: text=raw.decode("utf-8")
  except UnicodeError:
   unreadable[p]="not UTF-8";row.update(status="unreadable",reason=unreadable[p]);inventory.append(row);continue
  # All pinned inputs have LF line endings. Do not normalize source.
  if "\r" in text: raise ValueError("Review CR-containing source "+p)
  raws[p]=text;source[p]={"text":text,"sha":h};row.update(status="included")
 inventory.append(row)
assert set(ds.FILES)==set(raws),set(ds.FILES)^set(raws)
jwrite("pinned-inventory.json",{"revision":PIN,"projectPath":PREFIX.rstrip("/"),"files":inventory})
def physical(p): return raws[p].split("\n")[:-1] if raws[p].endswith("\n") else raws[p].split("\n")
def sid(p,a,z): return f"{p}#L{a}-L{z}"
def first(n): return min([n.lineno]+[d.lineno for d in getattr(n,"decorator_list",[])])
def names_of(n):
 targets=n.targets if isinstance(n,ast.Assign) else [n.target] if isinstance(n,(ast.AnnAssign,ast.AugAssign)) else []
 return [a.id for t in targets for a in ast.walk(t) if isinstance(a,ast.Name) and isinstance(a.ctx,ast.Store)]
def short(s,n=150): return " ".join(s.split())[:n]
def call_label(n):
 try: return ast.unparse(n)
 except (ValueError,TypeError): return "expression"
def sentence(s): return short(s).rstrip(".")+"."
def feature(p,n): return ds.MIXED.get((p,n),ds.FILES[p][0])
manifest={};byid={};lineids={};symbols={};trees={};class_nodes={};node_byid={};grouped=[]
def comment_for(p,name,kind,node,part=None):
 if part: return part,"Source-derived section description"
 if (p,name) in ds.COMMENTS:return ds.COMMENTS[p,name],"Reviewed source-derived explanation"
 if kind=="import": return "Import names used by this module.","Source-derived explanation"
 if kind=="type":
  doc=ast.get_docstring(node)
  if doc: return sentence(doc.splitlines()[0]),"Source docstring (first line, shortened)"
  bases=", ".join(call_label(b) for b in node.bases)
  return sentence("Define "+name+(" using "+bases if bases else "")),"Source-derived declaration description"
 if kind=="method":
  doc=ast.get_docstring(node)
  if doc: return sentence(doc.splitlines()[0]),"Source docstring (first line, shortened)"
  if name.split(".")[-1].startswith("test_"): return sentence("Exercise "+name.split(".")[-1][5:].replace("_"," ")),"Source-derived test intention (not an outcome)"
  # Use actual return/call names as evidence, not imagined behavior.
  calls=[]
  for x in ast.walk(node):
   if isinstance(x,ast.Call):
    q=call_label(x.func)
    if len(q)<42 and q not in calls and not q.startswith(("str","len","tuple","list","set","dict","isinstance","ValueError","int","print","bool")): calls.append(q)
  prefix=("Define "+name.replace(".__init__"," initialization"))
  return sentence(prefix+("; uses "+", ".join(calls[:2]) if calls else " with the declared inputs")),"Source-derived signature and call description"
 if name=="entrypoint": return "Run the module's local command entrypoint.","Source-derived explanation"
 if name.endswith(".fields"): return sentence("Declare "+name[:-7]+" fields and defaults"),"Source-derived declaration description"
 return sentence("Define "+name),"Source-derived declaration description"

# Start markers are syntax starts; complete source partition retains adjacent
# comments/blank separators and final delimiters. Same-line statements are one block.
def py_markers(p):
 tree=ast.parse(raws[p],filename=p);trees[p]=tree
 out=[]
 def add(n,name,kind,line=None,aliases=()):
  out.append({"line":first(n) if line is None else line,"name":name,"kind":kind,"node":n,"aliases":list(aliases)})
 def seq(body,owner=""):
  i=0
  while i<len(body):
   n=body[i]
   if isinstance(n,ast.Expr) and isinstance(n.value,ast.Constant) and isinstance(n.value.value,str) and i==0:
    i+=1;continue # docstring attached to header/import or next real block
   if isinstance(n,(ast.Import,ast.ImportFrom)):
    j=i+1
    while j<len(body) and isinstance(body[j],(ast.Import,ast.ImportFrom)): j+=1
    add(n,owner+"imports","import");i=j;continue
   if isinstance(n,ast.ClassDef):
    name=owner+n.name;add(n,name,"type",[first(n),n.lineno][0],[name]);class_nodes[p,name]=n
    seq(n.body,name+".");i+=1;continue
   if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):
    add(n,owner+n.name,"method",aliases=[owner+n.name]);i+=1;continue
   if owner and isinstance(n,(ast.Assign,ast.AnnAssign)):
    j=i+1
    while j<len(body) and isinstance(body[j],(ast.Assign,ast.AnnAssign)):j+=1
    aliases=[owner+a for x in body[i:j] for a in names_of(x)]
    add(n,owner+"fields","declaration",aliases=aliases);i=j;continue
   names=names_of(n)
   if isinstance(n,ast.If) and "__name__" in ast.unparse(n.test): name="entrypoint"
   elif names:name=", ".join(names)
   elif isinstance(n,ast.Expr) and isinstance(n.value,ast.Call): name=call_label(n.value.func)
   else:name=type(n).__name__+" statement"
   add(n,owner+name,"declaration",aliases=[owner+a for a in names]);i+=1
 seq(tree.body)
 return out

# Parse exact JSON spans via the standard decoder, without serializing source.
# Top-level object fields are source sections; repeated peer records are grouped
# in source order, up to five per coordinate, with explicit original identity list.
def json_markers(p):
 text=raws[p];dec=json.JSONDecoder();newline=[i for i,c in enumerate(text) if c=="\n"];out=[]
 def line(i):return bisect.bisect_left(newline,i)+1
 def ws(i):
  while i<len(text) and text[i].isspace():i+=1
  return i
 def value(i):
  a=ws(i);v,z=dec.raw_decode(text,a);return a,z,v
 def emit(i,name,description,records=None):
  obj={"line":line(i),"name":name,"kind":"config" if p in ("pricing.example.json","baseline-provenance.json") else "data","node":None,"aliases":[],"comment":description}
  if records: obj["records"]=records
  out.append(obj)
 def identity(v,idx):
  if isinstance(v,dict):
   for k in ("id","document_id","review_id","case","input_fixture_id","variant_id","file","name","criterion"):
    if isinstance(v.get(k),str): return v[k]
  return str(idx+1)
 def array(a,name):
  i=ws(a+1);items=[]
  while text[i]!="]":
   start,z,v=value(i);items.append((start,z,v));i=ws(z)
   if text[i]==",":i=ws(i+1)
   else: break
  if not items: return False
  # Do not split compact single-line arrays or non-record scalars.
  if not all(isinstance(v,dict) for _,_,v in items) or len({line(i) for i,_,_ in items})!=len(items):return False
  for j in range(0,len(items),5):
   group=items[j:j+5];ids=[identity(v,j+k) for k,(_,_,v) in enumerate(group)]
   emit(group[0][0],name+" "+", ".join(ids),sentence(f"{name}: {len(group)} consecutive synthetic or evaluation records ({', '.join(ids)})"),ids)
  return True
 def obj(a,parent="",depth=0):
  i=ws(a+1);pending=None
  while text[i]!="}":
   key,z=dec.raw_decode(text,i);vstart=ws(ws(z)+1);start,end,v=value(vstart);name=parent+key
   if isinstance(v,list) and v and all(isinstance(x,dict) for x in v) and line(start)!=line(end-1):
    emit(i,name,sentence("Introduce the "+name+" record collection"))
    if not array(start,name): pass
    pending=None
   elif isinstance(v,dict) and depth==0 and line(end-1)-line(start)>80:
    emit(i,name,sentence("Introduce "+name+" evaluation section"));obj(start,name+".",depth+1);pending=None
   elif isinstance(v,(dict,list)) and line(start)!=line(end-1):
    emit(i,name,sentence("Define the "+name+" section"));pending=None
   elif pending is None:
    emit(i,name+" metadata",sentence("Record "+name+" and adjacent scalar metadata"));pending=name
   i=ws(end)
   if text[i]==",":i=ws(i+1)
   else:break
 a=ws(0)
 if text[a]=="{":obj(a)
 elif text[a]=="[":
  if not array(a,"output records"): emit(a,"records","Record authored sample data.")
 else: emit(a,"value","Record the saved value.")
 return out

def text_markers(p):
 ls=physical(p);markers=[]
 def item(i,name,kind="config",comment=None,records=None):
  x={"line":i,"name":name,"kind":kind,"node":None,"aliases":[],"comment":comment or sentence("Describe "+name)}
  if records:x["records"]=records
  markers.append(x)
 if p.endswith(".md"):
  fenced=False
  for i,line in enumerate(ls,1):
   if re.match(r"^\s*(?:```|~~~)",line): fenced=not fenced
   if not fenced and (m:=re.match(r"^#{1,4}\s+(.+)$",line)):item(i,m[1],"markup",sentence("Document "+m[1]))
 elif p.endswith(".toml"):
  for i,line in enumerate(ls,1):
   if line.startswith("["):item(i,line.strip(),"config",sentence("Configure "+line.strip("[]")))
 elif p.endswith(".yaml"):
  for i,line in enumerate(ls,1):
   if re.match(r"^\w.*:",line):item(i,line.split(":")[0],"config",sentence("Define "+line.split(":")[0]+" vocabulary section"))
 elif p.endswith(".csv"):
  item(1,"CSV header and rows","data","Record the ordered synthetic comparison columns and rows.",[x.split(",",1)[0] for x in ls[1:] if x])
 else:
  item(1,p,"config","Record the pinned configuration or isolated dependency versions.")
 return markers

for p in raws:
 markers=py_markers(p) if p.endswith(".py") else json_markers(p) if p.endswith(".json") else text_markers(p)
 if not markers:markers=[{"line":1,"name":p,"kind":"config","node":None,"aliases":[],"comment":"Record the exact text artifact."}]
 # Deduplicate same-line starts (inline statements/JSON). Preserve aliases.
 merged=[]
 for m in sorted(markers,key=lambda m:m["line"]):
  if merged and merged[-1]["line"]==m["line"]:
   merged[-1]["aliases"]+=m["aliases"]
   merged[-1]["name"]+=", "+m["name"]
   if m.get("records"):merged[-1].setdefault("records",[]).extend(m["records"])
  else:merged.append(m)
 markers=merged;markers[0]["line"]=1
 blocks=[];n=len(physical(p))
 for i,m in enumerate(markers):
  a=m["line"];z=markers[i+1]["line"]-1 if i+1<len(markers) else n
  assert a<=z and any(x.strip() for x in physical(p)[a-1:z]),(p,m)
  bid=sid(p,a,z);name=m["name"];owner=name.rsplit(".",1)[0] if name.endswith(".fields") else None
  d=feature(p,owner or name)
  comment,origin=comment_for(p,name,m["kind"],m["node"],m.get("comment"))
  b={"start":a,"end":z,"kind":m["kind"],"name":short(name,200),"domain":d,"comment":comment,"commentOrigin":origin}
  if m.get("records"):b["recordIds"]=m["records"];grouped.append({"id":bid,"records":m["records"],"purpose":name})
  blocks.append(b);byid[bid]=dict(b,path=p,id=bid);node_byid[bid]=m["node"]
  for alias in m["aliases"]:symbols[p,alias]=bid
  # Full exact symbol for named declaration, including artifact metadata.
  symbols.setdefault((p,name),bid)
  for l in range(a,z+1):lineids[p,l]=bid
 primary,layer=ds.FILES[p]
 members={b["domain"] for b in blocks}
 if primary not in members:primary=C.Counter(b["domain"] for b in blocks).most_common(1)[0][0]
 # Stable source-index slots within each file & domain. Reusable renderer
 # additionally reserves all file/domain slots before construction begins.
 for d in members:
  bs=[b for b in blocks if b["domain"]==d];cols=math.ceil(math.sqrt(len(bs)));rows=math.ceil(len(bs)/cols)
  for i,b in enumerate(bs):
   row=i//cols;cnt=min(cols,len(bs)-row*cols)
   b["position"]={"x":(i%cols-(cnt-1)/2)*23,"y":(row-(rows-1)/2)*23,"z":0}
   byid[sid(p,b["start"],b["end"])]["position"]=b["position"]
 manifest[p]={"primary":primary,"layer":layer,"layerEvidence":ds.LAYERS[layer][1],"members":sorted(members),"blocks":blocks,"sha":source[p]["sha"]}
assert not set(ds.MIXED)-set(symbols),set(ds.MIXED)-set(symbols)

# Static source relationships (from consumer/reference site to target). Actual
# artifact output edges are producer -> artifact with source-before-target
# learning direction. Do not infer runtime call order.
edges={};constraints={};uncertain=[];external=[]
def excerpt(bid):b=byid[bid];return "\n".join(physical(b["path"])[b["start"]-1:b["end"]])
def edge(a,b,line,kind,method="Python AST / qualified symbol",confidence="high",direction="target-before-source",p=None):
 if not a or not b or a==b:return
 key=a,b
 p=p or byid[a]["path"];source_line=physical(p)[line-1]
 evidence=f"{p}:{line} {short(source_line,190)}"
 item={"from":a,"to":b,"kind":kind,"evidence":evidence,"evidencePath":p,"evidenceLine":line,"confidence":confidence,"extractionMethod":method,"learningDirection":direction}
 if key not in edges:edges[key]=item
 elif direction=="source-before-target":edges[key]=item # reviewed artifact direction overrides generic literal
def req(a,b,reason,category="structural"):
 if a and b and a!=b:constraints.setdefault((a,b),{"before":a,"after":b,"reason":reason,"category":category})
def ids(p):return [sid(p,b["start"],b["end"]) for b in manifest[p]["blocks"]]
def I(p,n):return symbols[p,n]
def findline(bid,needle):
 b=byid[bid];return next((i for i in range(b["start"],b["end"]+1) if needle in physical(b["path"])[i-1]),None)
def link(p,n,q,m,needle,kind="Reviewed reference",confidence="high"):
 a,b=I(p,n),I(q,m);line=findline(a,needle)
 if not line:raise ValueError((p,n,needle))
 edge(a,b,line,kind,"Reviewed exact source expression",confidence)
def art(p,n,q,needle,write=False):
 a=I(p,n);line=findline(a,needle)
 if not line:raise ValueError((p,n,needle))
 edge(a,ids(q)[0],line,"Artifact writes/checks" if write else "Artifact source read/reference","Reviewed path / producer or consumer","high","source-before-target" if write else "target-before-source")
 for b in ids(q):req(a,b,"Recorded artifact producer precedes saved data" if write else "Tracked artifact source precedes consumer","procedural") if write else req(b,a,"Tracked artifact source precedes consumer","procedural")
# Resolve modules and imported aliases (including nested imports).
modules={p.removesuffix(".py").replace("/","."):p for p in trees}
def imports_for(p,tree):
 global_alias={};local=C.defaultdict(dict)
 for n in ast.walk(tree):
  if not isinstance(n,(ast.Import,ast.ImportFrom)):continue
  a=lineids[p,n.lineno];table=global_alias if n in tree.body else local[a]
  for x in n.names:
   if isinstance(n,ast.ImportFrom):
    target=modules.get(n.module or "");symbol=x.name;alias=x.asname or x.name
    if target:
     b=symbols.get((target,symbol))
     if b:table[alias]=("symbol",target,symbol);edge(a,b,n.lineno,"Import")
     else:uncertain.append({"file":p,"line":n.lineno,"expression":str(n.module)+"."+symbol,"reason":"local import symbol unresolved"})
    else:external.append({"file":p,"line":n.lineno,"module":n.module,"symbol":symbol})
   else:
    target=modules.get(x.name);alias=x.asname or x.name.split(".")[0]
    if target:table[alias]=("module",target,"");edge(a,ids(target)[0],n.lineno,"Module import")
    else:external.append({"file":p,"line":n.lineno,"module":x.name})
 return global_alias,local
aliasmaps={p:imports_for(p,t) for p,t in trees.items()}
def resolve(p,key,aliases):
 if key in aliases:
  typ,q,n=aliases[key]
  return symbols.get((q,n)) if typ=="symbol" else None
 return symbols.get((p,key))
def klass(p,key,aliases):
 b=resolve(p,key,aliases)
 if b and byid[b]["kind"]=="type":return (byid[b]["path"],byid[b]["name"])
 return None
def member(cl,name,seen=None):
 if not cl:return None
 seen=set() if seen is None else seen
 if cl in seen:return None
 seen.add(cl);p,n=cl
 b=symbols.get((p,n+"."+name))
 if b:return b
 node=class_nodes.get(cl)
 if node:
  for base in node.bases:
   if isinstance(base,ast.Name) and (b:=member(klass(p,base.id,aliasmaps[p][0]),name,seen)):return b
 return None
for p,tree in trees.items():
 global_alias,local_alias=aliasmaps[p]
 for b in ids(p):
  block=byid[b];root=node_byid[b];aliases={**global_alias,**local_alias[b]}
  if block["kind"]=="import":
   for target in ids(p):
    if byid[target]["kind"]!="import":req(b,target,"Module import preamble precedes its declarations")
  for (q,cname),cn in class_nodes.items():
   if p==q and block["name"].startswith(cname+"."):
    req(I(p,cname),b,"Enclosing class header before body declaration")
  # Local names shadow imports; use bounded function-local bindings and
  # simple annotation/constructor receiver evidence, not bare method names.
  bindings={};locals_=set()
  owner=None
  if isinstance(root,(ast.FunctionDef,ast.AsyncFunctionDef)):
   owner=next(((p,c) for (q,c) in class_nodes if q==p and block["name"].startswith(c+".")),None)
   for arg in root.args.posonlyargs+root.args.args+root.args.kwonlyargs:
    locals_.add(arg.arg)
    if isinstance(arg.annotation,ast.Name) and (cl:=klass(p,arg.annotation.id,aliases)):bindings[arg.arg]=cl
   for v in ast.walk(root):
    if isinstance(v,ast.Name) and isinstance(v.ctx,ast.Store):locals_.add(v.id)
    if isinstance(v,(ast.Assign,ast.AnnAssign)) and isinstance(v.value,ast.Call) and isinstance(v.value.func,ast.Name):
     cl=klass(p,v.value.func.id,aliases)
     if cl:
      for k in names_of(v):bindings[k]=cl
   if owner:bindings.update(self=owner,cls=owner)
  # Walk only source nodes in this partition; no overlapping nested targets.
  for n in ast.walk(tree):
   l=getattr(n,"lineno",0)
   if not block["start"]<=l<=block["end"]:continue
   if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load):
    if n.id not in locals_ or n.id in local_alias[b]:
     target=resolve(p,n.id,aliases)
     if target:edge(b,target,l,"Symbol reference")
   if isinstance(n,ast.Attribute):
    if isinstance(n.value,ast.Name):
     k=n.value.id;alias=aliases.get(k)
     if alias and alias[0]=="module" and k not in locals_:edge(b,symbols.get((alias[1],n.attr)),l,"Module member reference")
     cl=bindings.get(k) or (klass(p,k,aliases) if k not in locals_ else None)
     target=member(cl,n.attr)
     if target:edge(b,target,l,"Typed member reference",confidence="medium" if k not in ("self","cls") else "high")
     elif cl and isinstance(n.ctx,ast.Load) and n.attr not in ("model_dump","model_validate","model_validate_json"):
      uncertain.append({"file":p,"line":l,"expression":call_label(n),"reason":"typed receiver member not indexed (external, inherited or instance attribute)"})
   if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name):
    k=n.func.value.id
    if k not in bindings and k not in aliases and k not in ("str","json","Path","re","os","sys"):
     # Dynamic receivers are not linked by same-name guessing.
     if n.func.attr in ("extract_once","propose","verify","finish","lookup","run_batch","model_validate","resolve","suggest"):
      uncertain.append({"file":p,"line":l,"expression":call_label(n.func),"reason":"dynamic receiver; only reviewed interface links added"})
# Reviewed cross-module dispatch and process entrypoints.
link("documents.py","extract_document","document_worker.py","main","document_worker.py","Subprocess command target")
link("extraction.py","extract_prepared","privacy.py","FixtureRegistry.verify","registry.verify(view)","Approved-view verification")
link("extraction.py","extract_prepared","extraction.py","Provider.extract_once","provider.extract_once","Protocol dispatch","medium")
link("extraction.py","InstructorProvider.extract_once","privacy.py","FixtureRegistry.verify","self.registry.verify","Approved-view verification")
link("rubric.py","InstructorRubricProvider.propose","privacy.py","FixtureRegistry.verify","verify(","Independent approved-view verification")
link("rubric.py","InstructorRubricProvider.propose","extraction.py","InstructorProvider._complete_once","_complete_once","Adapter transport")
link("scorecard.py","assemble_scorecard","rubric.py","RubricProvider.propose","provider.propose","Protocol dispatch","medium")
link("batch_pipeline.py","job_phase","batch_metrics.py","Meter.finish","meter.finish","Constructed meter method")
link("batch_pipeline.py","item_phase","batch_metrics.py","Meter.finish","meter.finish","Constructed meter method")
link("batch_metrics.py","Meter.extract_once","extraction.py","Provider.extract_once","self.extractor.extract_once","Injected protocol dispatch","medium")
link("batch_metrics.py","Meter.propose","rubric.py","RubricProvider.propose","self.rubric.propose","Injected protocol dispatch","medium")
# Do not infer provider behavior from a test double; both adapters are taught
# before the actual assembly and pipeline surfaces via separate prerequisites.
art("fixtures/make_corpus.py","entrypoint","fixtures/corpus.json","OUT.write_text",True)
art("generate_fixtures.py","generate","fixtures/corpus.json","CORPUS.read_text")
art("generate_fixtures.py","main","evals/fixture_manifest.json","MANIFEST.write_text",True)
art("privacy.py","FixtureRegistry.__init__","fixtures/corpus.json","fixtures/corpus.json")
art("privacy.py","FixtureRegistry.__init__","evals/fixture_manifest.json","evals/fixture_manifest.json")
art("skill_matching.py","SkillMap.__init__","skills_map.yaml","skills_map.yaml")
art("verify_baseline.py","verify","baseline-provenance.json","baseline-provenance.json")
art("baseline_run.py","main","evals/fixture_manifest.json","fixture_manifest.json")
art("identity_probe.py","variant_registry","fixtures/identity_variants.json","identity_variants.json")
art("test_summary.py","entrypoint","evals/batch7_test_summary.json","args.output.open",True)
art("gold_build.py","build","fixtures/corpus.json","corpus")
art("gold_build.py","build","evals/fixture_manifest.json","manifest")
art("gold_build.py","main","evals/gold_v1.json","write_text",True)
art("benchmark_run.py","main","evals/gold_v1.json","load_json(GOLD)")
art("benchmark_run.py","main","evals/batch5_scripted_outputs.json","batch5_scripted_outputs.json",True)
art("benchmark_run.py","main","evals/batch5_scripted_metrics.json","batch5_scripted_metrics.json",True)
# Live preflight report was captured via stdout redirection in Batch 5, not written
# by benchmark_run.py. This procedural prerequisite is separate from literal edges.
for b in ids("evals/batch5_live_status.json"):
 req(I("benchmark_run.py","pending"),b,"Recorded preflight status is stdout from the pending report builder","procedural")

art("batch2_probe.py","main","evals/batch2_validation_report.json","batch2_validation_report.json",True)
art("batch3_probe.py","main","evals/batch3_scorecards.json","batch3_scorecards.json",True)
art("batch4_probe.py","main","evals/batch4_demo_report.json","batch4_demo_report.json",True)
art("batch4_probe.py","main","evals/batch4_demo_comparison.csv","batch4_demo_comparison.csv",True)
for i in range(1,6):art("batch4_probe.py","main",f"evals/batch4_demo_scorecards/DOC-{i:03}.md","scorecard_markdown(item,batch)",True)
art("identity_probe.py","main","evals/batch4_identity_report.json","batch4_identity_report.json",True)
art("reference_eval.py","reference","evals/gold_v1.json","gold_v1.json")
art("reference_eval.py","main","evals/batch5_reference_order.json","batch5_reference_order.json",True)
art("identity_eval.py","main","evals/batch5_identity_pairs.json","batch5_identity_pairs.json",True)
art("adversarial_eval.py","capture","fixtures/adversarial_v1.json","adversarial_v1.json")
art("adversarial_eval.py","main","evals/batch5_adversarial_report.json","batch5_adversarial_report.json",True)
art("workload_eval.py","main","evals/batch5_workload.json","batch5_workload.json",True)
# Reviewed direct artifact references in source, including tests and docs.
# Only exact paths or unique basenames in string constants are considered.
writers={(e["from"],byid[e["to"]]["path"]) for e in edges.values() if e["learningDirection"]=="source-before-target"}
for p,t in trees.items():
 for n in ast.walk(t):
  if not isinstance(n,ast.Constant) or not isinstance(n.value,str):continue
  candidates=[q for q in raws if n.value==q or n.value==pathlib.PurePosixPath(q).name]
  if len(candidates)!=1:continue
  q=candidates[0];b=lineids[p,n.lineno]
  if p==q or (b,q) in writers:continue
  # A literal alone need not be a read. Static reference only, not a hard order.
  producer_path=any(byid[w]["path"]==p and target==q for w,target in writers)
  edge(b,ids(q)[0],n.lineno,"Artifact destination declaration" if producer_path else "Artifact path literal","Exact AST string literal; destination independently reviewed" if producer_path else "Exact AST string literal","medium","source-before-target" if producer_path else "target-before-source")
# Documented commands map to actual entrypoints (not shell execution).
for p in raws:
 if not p.endswith(".md"): continue
 for l,s in enumerate(physical(p),1):
  for m in re.finditer(r"\b(?:python|streamlit\s+run)\s+([\w/]+\.py)\b",s):
   q=m[1]
   if q in trees:
    target=symbols.get((q,"entrypoint")) or symbols.get((q,"main"))
    if target:edge(lineids[p,l],target,l,"Documented command","Exact documented command target","high")
# Local prerequisites independent of mapped references. No runtime-loop ordering.
setup=[b for p in (".python-version",".gitignore",".env.example","pyproject.toml") for b in ids(p)]
for p in trees:
 for a in setup:req(a,ids(p)[0],"Project configuration before Python imports","pedagogical")
for a in ids("schemas.py"):
 for sample in ("fixtures/sample_candidate.json","fixtures/sample_job_specs.json","fixtures/sample_scorecard.json"):
  for b in ids(sample):req(a,b,"Teach the typed contracts before their authored sample records","pedagogical")
 for p,n in (("extraction.py","extract_prepared"),("scorecard.py","assemble_scorecard"),("rubric.py","verify_proposal")):
  req(a,I(p,n),"Complete typed data contracts before dependent validation/assembly","pedagogical")
for p,n,q,m,reason in [
 ("documents.py","extract_document","privacy.py","prepare_document","Local parsing before private-data gate"),
 ("privacy.py","prepare_document","extraction.py","extract_prepared","Approved local view before any model request"),
 ("privacy.py","prepare_document","extraction.py","InstructorProvider._complete_once","Teach local parsing and approval before provider transport"),
 ("privacy.py","prepare_document","rubric.py","InstructorRubricProvider.propose","Teach private-data boundary before rubric request"),
 ("privacy.py","FixtureRegistry.verify","extraction.py","InstructorProvider.extract_once","Registry verification before provider request"),
 ("grounding.py","verify_grounding","extraction.py","extract_prepared","Validate source facts before extraction completion"),
 ("extraction.py","safe_feedback","extraction.py","extract_prepared","Sanitized bounded retry policy before completion"),
 ("extraction.py","InstructorProvider._complete_once","extraction.py","extract_prepared","Teach bounded concrete provider implementation before consuming protocol"),
 ("skill_matching.py","coverage_for","scorecard.py","assemble_scorecard","Coverage before score arithmetic"),
 ("experience.py","compute_experience","scorecard.py","assemble_scorecard","Precision bounds and interval union before scorecard"),
 ("rubric.py","verify_proposal","scorecard.py","assemble_scorecard","Quote and relevance verification before credit"),
 ("rubric.py","reconcile_rubric","scorecard.py","assemble_scorecard","Reconcile verified rubric before scorecard"),
 ("rubric.py","InstructorRubricProvider.propose","scorecard.py","assemble_scorecard","Teach concrete approved rubric adapter before assembly"),
 ("batch_pipeline.py","process_batch","exports.py","comparison_rows","Actual batch result producer before export consumer"),
 ("batch_pipeline.py","run_batch","app.py","render","Shared batch workflow before Streamlit"),
 ("batch_pipeline.py","run_batch","batch_run.py","main","Shared batch workflow before local CLI"),
 ("evaluation.py","evaluate","benchmark_run.py","main","Field metric aggregation before benchmark orchestration"),
 ("gold_build.py","build","reference_eval.py","reference","Source-reviewed gold label producer before reference groups"),
 ("batch_pipeline.py","process_batch","workload_eval.py","capture","Actual batch orchestration before timing workload"),
 ]:req(I(p,n),I(q,m),reason,"pedagogical")
# Feature test modules require production definitions they explicitly import,
# already mapped by AST. Tests and documentation are taught after their actual
# producer artifacts when a direct reference is present.
# Hard constraints first, add static pairs deterministically when acyclic.
graph={b:set() for b in byid};indegree=dict.fromkeys(byid,0)
def reachable(a,b):
 stack=[a];seen=set()
 while stack:
  x=stack.pop()
  if x==b:return True
  if x not in seen:seen.add(x);stack.extend(graph[x]-seen)
 return False
def insert(a,b):
 if b in graph[a]:return True
 if reachable(b,a):return False
 graph[a].add(b);indegree[b]+=1;return True
for a,b in constraints:
 if not insert(a,b):raise ValueError("Hard constraint cycle: "+repr(constraints[a,b]))
def desired(e):return (e["from"],e["to"]) if e["learningDirection"]=="source-before-target" else (e["to"],e["from"])
# Derive SCCs of unfiltered static+hard graph; preserve evidence of cycles.
combined={b:set(graph[b]) for b in byid}
for e in edges.values(): a,b=desired(e);combined[a].add(b)
def scc(g):
 sys.setrecursionlimit(max(10000,len(g)*3));index={};low={};stack=[];on=set();groups=[]
 def visit(v):
  index[v]=low[v]=len(index);stack.append(v);on.add(v)
  for w in sorted(g[v]):
   if w not in index:visit(w);low[v]=min(low[v],low[w])
   elif w in on:low[v]=min(low[v],index[w])
  if low[v]==index[v]:
   c=[]
   while True:
    w=stack.pop();on.remove(w);c.append(w)
    if v==w:break
   if len(c)>1:groups.append(sorted(c))
 for v in sorted(g):
  if v not in index:visit(v)
 return groups
cycles=scc(combined);deferred=[]
for e in sorted(edges.values(),key=lambda e:(e["confidence"]!="high",e["kind"]=="Artifact path literal",e["from"],e["to"])):
 a,b=desired(e)
 if not insert(a,b):deferred.append(e)
# Phase preference derives from domain, then file responsibility and local source
# order. Preserve locality when possible without violating prerequisites.
domain_order={d:i for i,d in enumerate(d for _,ds_ in ds.SECTIONS for d in ds_)}
def priority(b):
 x=byid[b];p=x["path"];layer=manifest[p]["layer"]
 return (2 if layer=="Documentation" else 1 if p.startswith("tests/") or p=="tools/browser_smoke.py" else 0,domain_order[manifest[p]["primary"]],p,x["start"])
ready={b for b,k in indegree.items() if k==0};plan=[];last=None
while ready:
 best=min(ready,key=priority)
 # Prefer same physical file within comparable broad phase; dependencies win.
 local=[b for b in ready if byid[b]["path"]==last and priority(b)[0]==priority(best)[0]]
 if local:best=min(local,key=lambda b:byid[b]["start"])
 ready.remove(best);plan.append(best);last=byid[best]["path"]
 for to in graph[best]:
  indegree[to]-=1
  if indegree[to]==0:ready.add(to)
assert len(plan)==len(byid)
def eventize(order):
 events=[];seen=set()
 for b in order:
  p=byid[b]["path"]
  if p not in seen:seen.add(p);events.append("file:"+p)
  events.append(b)
 return events
events=eventize(plan);pos={b:i+1 for i,b in enumerate(events)}
initial=eventize(sorted(byid,key=lambda b:(byid[b]["path"],byid[b]["start"])));before={b:i+1 for i,b in enumerate(initial)}
def violated(e,where):a,b=desired(e);return where[a]>=where[b]
residual=[e for e in edges.values() if violated(e,pos)]
assert not [x for x in constraints.values() if pos[x["before"]]>=pos[x["after"]]]
# Consecutive actual learning domains are labeled by broad pedagogical section;
# revisits are explicit rather than claiming forced chronology.
section={d:s for s,dd in ds.SECTIONS for d in dd};phases=[]
for b in plan:
 name=("Verification tests" if byid[b]["path"].startswith("tests/") else "Documentation and local use" if manifest[byid[b]["path"]]["layer"]=="Documentation" else section[manifest[byid[b]["path"]]["primary"]])
 if not phases or phases[-1]["name"]!=name:phases.append({"name":name,"ids":[]})
 phases[-1]["ids"].append(b)
counts={d:{"blocks":0,"primary":0,"members":0} for d in ds.DOMAINS}
layers=C.Counter();kinds=C.Counter();mixed={};lines=0;nonblank=0
for p,f in manifest.items():
 counts[f["primary"]]["primary"]+=1;layers[f["layer"]]+=1
 for d in f["members"]:counts[d]["members"]+=1
 if len(f["members"])>1:mixed[p]=[{"range":[b["start"],b["end"]],"symbol":b["name"],"domain":b["domain"]} for b in f["blocks"]]
 for b in f["blocks"]:counts[b["domain"]]["blocks"]+=1;kinds[b["kind"]]+=1
 lines+=len(physical(p));nonblank+=sum(bool(x.strip()) for x in physical(p))
assert all(x["blocks"] for x in counts.values())
audit={"tracked":len(inventory),"files":len(manifest),"excluded":excluded,"unreadable":unreadable,"blocks":len(byid),"steps":len(events),"counts":counts,"layers":dict(layers),"blockKinds":dict(kinds),"mixedFiles":len(mixed),"sourceLines":lines,"sourceNonblank":nonblank,"coveredNonblank":nonblank,"edges":len(edges),"hardConstraints":len(constraints),"hardViolations":0,"beforeStaticViolations":sum(violated(e,before) for e in edges.values()),"beforeHardViolations":sum(before[c["before"]]>=before[c["after"]] for c in constraints.values()),"residualEdges":residual,"combinedSCCs":len(cycles),"deferredEdges":len(deferred),"fileSwitches":sum(byid[a]["path"]!=byid[b]["path"] for a,b in zip(plan,plan[1:])),"groupedRecords":sum(len(x["records"]) for x in grouped),"recordGroups":len(grouped),"unresolved":len(uncertain),"externalImportSites":len(external),"phaseRuns":len(phases)}
jwrite("dependency-audit.json",{"revision":PIN,"audit":audit,"constraints":list(constraints.values()),"cycles":cycles,"cycleDeferred":deferred,"unresolved":uncertain,"externalImports":external,"groups":grouped,"mixedRanges":mixed})
# Map the actual V1 replay, not a synthetic predecessor. Unchanged ranges
# keep IDs; edited files use same qualified source symbol / heading, with a
# reviewed mapping of replaced README sections. No removed code invented.
def old_file(name):
 return git("show",f"{V1_IDE}:resume-jd-matcher/{name}").decode()
old_meta=json.loads(old_file("project-data.js").splitlines()[0].removeprefix("window.RESUME_JD_DATA=").removesuffix(";"))
old_manifest={}
for fn in json.loads(old_file("assets.json"))["scripts"]:
 if fn.startswith("manifest-"):
  old_manifest.update(json.loads(old_file(fn).removeprefix("Object.assign(window.RESUME_JD_DATA.manifest,").removesuffix(");\n")))
renamed_readme={"Reproduce the foundation":"Local run","Batch 2 document extraction":"Evidence and methodology","Batch 3 matching and scoring":"Evidence and methodology","Batch 4 local application and batch exports":"Local run","Batch 5 evaluation and robustness":"Evidence and methodology","Original baseline (only on authorized synthetic fixtures)":"Preserved baseline and authorized live comparison","Structure":"Architecture"}
migrated={};replaced=[]
for p,f in old_manifest.items():
 assert p in manifest
 migrated["file:"+p]="file:"+p
 for old in f["blocks"]:
  oid=sid(p,old["start"],old["end"])
  name=renamed_readme.get(old["name"],old["name"]) if p=="README.md" else old["name"]
  choices=[b for b in manifest[p]["blocks"] if b["name"]==name and b["kind"]==old["kind"]]
  # Same path/range in unchanged bytes is authoritative even on repetitive data.
  if f["sha"]==manifest[p]["sha"]: assert oid in byid; target=oid
  else:
   if len(choices)>1:
    src=git("show",f"{V1_PIN}:{PREFIX}{p}").decode().splitlines()
    text="\n".join(src[old["start"]-1:old["end"]])
    choices=[b for b in choices if "\n".join(physical(p)[b["start"]-1:b["end"]])==text]
   assert len(choices)==1,(p,old["name"],choices)
   target=sid(p,choices[0]["start"],choices[0]["end"])
   replaced.append({"old":oid,"oldSymbol":old["name"],"new":target,"newSymbol":name})
  migrated[oid]=target
assert set(migrated)==set(old_meta["events"])
prefix=[0];seen=set();extra=[]
for oid in old_meta["events"]:
 target=migrated[oid];seen.add(target);prefix.append(max(prefix[-1],pos[target]));extra.append(prefix[-1]-len(seen))
migration={"oldRevision":V1_PIN,"oldIDECommit":V1_IDE,"oldTag":"resume-jd-matcher-code-ide-v1-"+V1_PIN[:12],"oldResumeKey":"resume-jd-matcher.code-ide.resume.v1."+V1_PIN[:12],"oldEvents":old_meta["events"],"map":migrated,"prefix":prefix,"maxExtraEvents":max(extra),"changedFileMappings":replaced}
jwrite("migration-audit.json",migration)
# Versioned scripts are bounded-size deterministic chunks, not fetched mutable source.
meta={"id":"resume-jd-matcher","name":"Resume ↔ Job Description Matcher","revision":PIN,"replayVersion":2,"orderKind":"Reconstructed dependency-informed learning replay; not runtime or commit chronology","palette":{d:v[2] for d,v in ds.DOMAINS.items()},"domainTitles":{d:v[0] for d,v in ds.DOMAINS.items()},"descriptions":{d:v[1] for d,v in ds.DOMAINS.items()},"layerPalette":{d:v[0] for d,v in ds.LAYERS.items()},"layerDescriptions":{d:v[1] for d,v in ds.LAYERS.items()},"sections":ds.SECTIONS,"manifest":{},"edges":[],"phases":phases,"events":events,"audit":{k:v for k,v in audit.items() if k not in ("residualEdges","excluded","unreadable")}}
write("project-data.js","window.RESUME_JD_DATA="+compact(meta)+";\nwindow.RESUME_JD_SOURCE_PARTS={};\n")
assets=["project-data.js"]
write("migration.js","window.RESUME_JD_DATA.migration="+compact(migration)+";\n");assets.append("migration.js")
def chunks(values,limit=90000):
 group=[];size=0
 for x in values:
  sz=len(compact(x).encode())+2
  if group and size+sz>limit:yield group;group=[];size=0
  group.append(x);size+=sz
 if group:yield group
for stem,obj,target in [("source",source,"window.RESUME_JD_SOURCE_PARTS"),("manifest",manifest,"window.RESUME_JD_DATA.manifest")]:
 for i,group in enumerate(chunks(list(obj.items())),1):
  n=f"{stem}-{i:02d}.js";write(n,"Object.assign("+target+","+compact(dict(group))+");\n");assets.append(n)
for i,group in enumerate(chunks(list(edges.values())),1):
 n=f"edges-{i:02d}.js";write(n,"window.RESUME_JD_DATA.edges.push(..."+compact(group)+");\n");assets.append(n)
jwrite("assets.json",{"revision":PIN,"version":"v2-"+PIN[:12],"scripts":assets+["code-ide.js"]})
# A separate factual history, no source-block chronology inferred.
history=[]
log=git("log","--reverse","--format=%H%x00%aI%x00%cI%x00%an%x00%s",PIN,"--","resume-jd-matcher/").decode().splitlines()
for line in log:
 h,author_date,commit_date,author,msg=line.split("\0")
 changed=git("diff-tree","--no-commit-id","--name-status","-r",h,"--","resume-jd-matcher/").decode().splitlines()
 history.append({"commit":h,"authored":author_date,"committed":commit_date,"author":author,"message":msg,"paths":changed})
jwrite("authored-history.json",{"revision":PIN,"commits":history,"scope":"Reachable Day 05 path history through application pin; actual metadata and changed paths, not inferred block authoring chronology."})
# Audits are exact range table + explicit residual pairs, not narrative-only claims.
linesout=["# Day 05 — source coverage and dependency audit","",f"Application pin: [{PIN}](https://github.com/sabareeshrao/Coordinates-of-Project/tree/{PIN}/resume-jd-matcher/project). Reconstructed educational replay; **not chronological authoring or runtime execution**.","",f"- {audit['tracked']} tracked files; {audit['files']} indexed; {len(excluded)} excluded; {len(unreadable)} unreadable.",f"- {audit['blocks']} source coordinates + {audit['files']} empty file creations = **{audit['steps']} replay events**; {len(counts)} populated domains; {len(mixed)} mixed files.",f"- {lines} mapped physical lines, {nonblank}/{nonblank} nonblank lines; no overlap or unmapped included ranges.",f"- {len(edges)} directed source-reference pairs; {len(constraints)} separate hard prerequisites; before source-path order: {audit['beforeStaticViolations']} static / {audit['beforeHardViolations']} hard violations; after: {len(residual)} static exceptions / 0 hard violations.",f"- {len(cycles)} combined strongly connected components; {len(deferred)} static pairs deferred to preserve hard constraints; {audit['fileSwitches']} block-level file switches (not an optimum).",f"- {len(uncertain)} unresolved typed/dynamic reference sites, {len(external)} external import sites; see dependency-audit.json. No complete dynamic call graph.", "", "## Domains", "", "| ID / title | Blocks | Primary files | Member files | Responsibility |","|---|---:|---:|---:|---|"]
for d,c in counts.items():
 title,desc,_=ds.DOMAINS[d];linesout.append(f"| {d} / {title} | {c['blocks']} | {c['primary']} | {c['members']} | {desc} |")
linesout+=["","Domains are educational, not official package names. Primary file counts sum to indexed files; overlapping member counts are intentional. Technical layer is independent of functional domain.","","## Technical layers","","| Layer | Files | Evidence |","|---|---:|---|"]
for l,n in layers.items():linesout.append(f"| {l} | {n} | {ds.LAYERS[l][1]} |")
linesout+=["",f"Block kinds: {dict(kinds)}.","","## Extraction and grouping","", "Python AST: module import groups, class header, contiguous same-class field declarations, individual methods/functions/tests (decorators included), module declarations and command guards. Nested functions remain in their enclosing block; inline same-line statements are merged. Comments/whitespace between syntax starts attach to adjacent blocks, including final delimiters. JSON decoder extracts key/array spans; same-purpose consecutive peer records grouped in original order up to five, identities retained (ordinal only when no explicit ID). Markdown headings outside fences, TOML sections, YAML top-level sections, CSV header/ordered rows, and simple text settings are conservative line-aware fallbacks. All included bytes are embedded exactly. The group list in dependency-audit.json records all original record identities and ranges. No parser-generated code or invented comments. Position slots are source-index derived, independent of replay, scoped UI reserves full slots; overview intentional compact/expanded changes can relocate clusters.","","## Excluded files (exact pinned access)",""]
for p,r in excluded.items():linesout.append(f"- [{p}](https://github.com/sabareeshrao/Coordinates-of-Project/blob/{PIN}/{PREFIX}{p}): {r}")
linesout+=["","Generated fixture binaries, .venv, credentials, private inputs, results directories and local caches are not tracked; regenerate authorized fictional fixtures via generate_fixtures.py. No unpublished input is embedded.","","## Complete mapped range, primary/member and event inventory",""]
for p,f in manifest.items():
 linesout.extend([f"### {p}",f"Blob `{f['sha']}`; primary **{f['primary']}**; layer **{f['layer']}**; members {', '.join(f['members'])}; creation step **{pos['file:'+p]}**.","","| Lines | Event | Kind | Symbol | Domain |","|---|---:|---|---|---|"])
 for b in f["blocks"]:
  name=b["name"].replace("|","\\|");linesout.append(f"| {b['start']}–{b['end']} | {pos[sid(p,b['start'],b['end'])]} | {b['kind']} | {name} | {b['domain']} |")
 linesout.append("")
linesout+=["## Residual static ordering exceptions","", "Hard constraints have priority; original evidence is retained even when a static reference cannot be taught before its consumer. See SCCs and deferred pairs in dependency-audit.json.",""]
for e in residual:linesout.append(f"- `{e['from']}` (step {pos[e['from']]}) → `{e['to']}` (step {pos[e['to']]}); {e['kind']}; {e['evidence']}; {e['learningDirection']}.")
linesout+=["","## Learning phase runs","", "See exact ordered block IDs and creation events in project-data.js. File revisits are permitted. Actual V1 saved progress maps by stable range or reviewed changed symbol/heading; see migration-audit.json. Every prior prefix maps to the minimum new prefix containing its mapped events. Maximum extra events: "+str(migration["maxExtraEvents"])+".",""]
for phase in phases:linesout.append(f"- {pos[phase['ids'][0]]}–{pos[phase['ids'][-1]]}: {phase['name']} ({len(phase['ids'])} blocks)")
write("coverage.md","\n".join(linesout)+"\n")
# Readable audit view, separate from full Markdown and machine-readable evidence.
def esc(s):return html.escape(str(s))
style="<style>body{font:15px system-ui;background:#1e1f22;color:#e1e1e1;max-width:1100px;margin:24px auto;padding:0 18px}a{color:#8eb5ff}table{width:100%;border-collapse:collapse;margin:15px 0}th,td{padding:8px;text-align:left;border-bottom:1px solid #41444a;vertical-align:top}th{color:#b6c4de}code{color:#e2c585;overflow-wrap:anywhere}details{padding:10px;border-bottom:1px solid #41444a}summary{cursor:pointer}h1{font-size:24px}h2{font-size:18px}</style>"
head="<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
h=[head,"<title>Day 05 · Source coverage</title>",style,"<h1>Resume ↔ Job Description Matcher — Coverage</h1><p><a href='index.html'>Open coordinate IDE</a> · <a href='history.html'>Git history</a> · <a href='dependency-audit.json'>Dependency audit</a> · <a href='coverage.md'>Complete Markdown audit</a></p>",
 f"<p>Application revision <code>{PIN}</code>. Educational replay, not runtime or original chronology.</p><ul>"]
for line in linesout[4:10]:h.append("<li>"+esc(line.lstrip("- "))+"</li>")
h.append("</ul><h2>Functional domains</h2><table><tr><th>Responsibility</th><th>Coordinates</th><th>Primary files</th><th>Member files</th></tr>")
for d,c in counts.items():h.append(f"<tr><td style='color:{ds.DOMAINS[d][2]}'>{esc(ds.DOMAINS[d][0])}<br><span style='color:#b6bcc6'>{esc(ds.DOMAINS[d][1])}</span></td><td>{c['blocks']}</td><td>{c['primary']}</td><td>{c['members']}</td></tr>")
h.append("</table><h2>Exact source ranges and replay positions</h2>")
for p,f in manifest.items():
 h.append(f"<details><summary>{esc(p)} · {len(f['blocks'])} blocks · step {pos['file:'+p]} creates file</summary><p>Primary: {esc(ds.DOMAINS[f['primary']][0])} · {esc(f['layer'])} · <a href='https://github.com/sabareeshrao/Coordinates-of-Project/blob/{PIN}/{PREFIX}{esc(p)}'>Pinned source</a></p><table><tr><th>Lines</th><th>Step</th><th>Symbol</th><th>Domain</th></tr>")
 for b in f["blocks"]:h.append(f"<tr><td>{b['start']}–{b['end']}</td><td>{pos[sid(p,b['start'],b['end'])]}</td><td>{esc(b['name'])}</td><td>{esc(ds.DOMAINS[b['domain']][0])}</td></tr>")
 h.append("</table></details>")
h.append("<h2>Exclusions and limitations</h2><ul>")
for p,r in excluded.items():h.append(f"<li><a href='https://github.com/sabareeshrao/Coordinates-of-Project/blob/{PIN}/{PREFIX}{esc(p)}'>{esc(p)}</a> — {esc(r)}</li>")
h.append("</ul><p>All generated documents and private local results are out of scope. Static links are not runtime traces. See the full audit for grouping rules, exact constraints and uncertainty.</p></html>")
write("coverage.html","".join(h))
h=[head,"<title>Day 05 · Git history</title>",style,"<h1>Actual authored history</h1><p><a href='index.html'>Open coordinate IDE</a> · <a href='history-audit.md'>History audit</a> · <a href='authored-history.json'>Commit metadata</a></p><p>Actual commit dates and changed paths, not the authoring chronology of individual blocks. History includes application milestones, the two V1 IDE/evidence commits and the final application update. The learning replay is independently reconstructed.</p><table><tr><th>Commit</th><th>Authored date</th><th>Message</th><th>Day 05 paths</th></tr>"]
for c in history:h.append(f"<tr><td><a href='https://github.com/sabareeshrao/Coordinates-of-Project/commit/{c['commit']}'>{c['commit'][:12]}</a></td><td>{esc(c['authored'])}</td><td>{esc(c['message'])}</td><td>{len(c['paths'])}</td></tr>")
h.append("</table><p>Original upstream: <a href='https://github.com/ashishpatel26/500-AI-Agents-Projects/tree/e48f78ccf182746d4f01e2093fe2ccd884269656/agents/09-resume-parser-agent'>archived MIT parser</a>. The archive is not the enhanced application and is not part of its replay.</p></html>")
write("history.html","".join(h))
print(json.dumps({k:v for k,v in audit.items() if k not in ("counts","layers","residualEdges","excluded","unreadable")},indent=2))
