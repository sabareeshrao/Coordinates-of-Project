"""Generate exact Day 06 source Coordinate IDE from immutable Git blobs. Standard library only; no app execution.
Usage: python generate-data.py [output-directory]
"""
import ast
import bisect
import collections as C
import hashlib
import gzip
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
PIN="03298d98150c4eb1f4dd1ce911319819b236a1f8"
PREFIX="self-critiquing-writer/project/"
WORKFLOW=".github/workflows/self-critiquing-writer.yml"
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location("domain_spec",HERE/"domain-spec.py")
ds=importlib.util.module_from_spec(spec);spec.loader.exec_module(ds)
def git(*args): return subprocess.check_output(["git","-C",str(REPO),*args])
def compact(x): return json.dumps(x,ensure_ascii=False,separators=(",",":"))
def write(n,x): (OUT/n).write_text(x,encoding="utf-8")
def jwrite(n,x): write(n,compact(x)+"\n")
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def sha(b): return hashlib.sha256(b).hexdigest()

# Inventory the whole Day 06 project tree and its actual CI definition at the Git pin.
inventory=[];raws={};source={};excluded={};unreadable={};gitpaths={}
for row in git("ls-tree","-rl","-z",PIN,"self-critiquing-writer/",WORKFLOW).split(b"\0"):
 if not row: continue
 meta,full=row.decode().split("\t",1);mode,typ,h,size=meta.split()
 p=full.removeprefix(PREFIX) if full.startswith(PREFIX) else full
 raw=git("cat-file","blob",h);assert blob(raw)==h and len(raw)==int(size)
 reason=("Batch planning/handoff record, not enhanced application implementation." if not full.startswith(PREFIX) and full!=WORKFLOW else
  "Generated measured/scripted evidence or screenshot, not authored implementation; preserved at exact Git path." if p.startswith("results/") else
  "Generated dependency resolver lock; the corresponding authored pyproject is indexed; exact lock preserved at Git pin." if p.endswith("uv.lock") else
  "Unmodified archived upstream notebook/license/config; isolated enhanced baseline wrapper and provenance indexed, upstream bytes available separately." if p.startswith("baseline/upstream/") else
  "Empty package marker contains no meaningful source coordinate." if not raw else None)
 record={"path":p,"gitPath":full,"sha":h,"sha256":sha(raw),"size":int(size),"mode":mode}
 if reason: excluded[p]=reason;record.update(status="excluded",reason=reason)
 else:
  ds.classify(p)
  try:text=raw.decode("utf-8")
  except UnicodeError:
   unreadable[p]="not UTF-8";record.update(status="unreadable",reason=unreadable[p]);inventory.append(record);continue
  if "\r" in text:raise ValueError("Review CR-containing source "+p)
  raws[p]=text;source[p]={"text":text,"sha":h};gitpaths[p]=full;record.update(status="included")
 inventory.append(record)
assert not unreadable
jwrite("pinned-inventory.json",{"revision":PIN,"projectPath":PREFIX.rstrip("/"),"workflowPath":WORKFLOW,"files":inventory})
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
def feature(p,n): return ds.domain_for(p,n)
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
 if isinstance(node,ast.With): return sentence("Execute "+name),"Source-derived context manager expression"
 if isinstance(node,ast.If):return sentence("Conditional "+name),"Source-derived condition"
 if isinstance(node,ast.Assign) and isinstance(node.value,ast.Call):
  return sentence("Assign "+name+" using "+short(call_label(node.value.func),48)),"Source-derived assignment"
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
   elif isinstance(n,ast.With):name="with "+short(call_label(n.items[0].context_expr),80)
   elif isinstance(n,ast.If):name="if "+short(call_label(n.test),80)
   elif isinstance(n,ast.Try):name="try block"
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
  obj={"line":line(i),"name":name,"kind":"config" if p in ("baseline/provenance.json","evals/manifest.json") else "data","node":None,"aliases":[],"comment":description}
  if records: obj["records"]=records
  out.append(obj)
 def identity(v,idx):
  if isinstance(v,dict):
   for k in ("task_id","id","local_path","path","name","criterion"):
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
 elif p.endswith(".jsonl"):
  records=[json.loads(v) for v in ls]
  key="id" if p.endswith("tasks.jsonl") else "task_id"
  for i in range(0,len(records),5):
   ids=[x[key] for x in records[i:i+5]]
   group="Acquisition" if i<10 else "Held-out"
   identity=", ".join(ids)
   item(i+1,group+" "+identity,"data",sentence(group+" "+("technical tasks" if key=="id" else "scripted candidate evidence")+" "+identity),ids)
 elif p.endswith(".cjs"):
  # Conservative start-marker fallback for this reviewed JS file: global declarations,
  # named functions and the outer run call. Nested functions stay in their parent.
  for i,line in enumerate(ls,1):
   m=re.match(r"^(?:async )?function (\w+)\b",line)
   if m:item(i,m[1],"method",sentence("Define browser automation "+m[1]));continue
   m=re.match(r"^const (\w+)\s*=",line)
   if m:item(i,m[1],"declaration",sentence("Declare browser automation "+m[1]));continue
   if line.startswith("run().catch("):item(i,"entrypoint","declaration","Run browser acceptance and report failures.")
 elif p==WORKFLOW:
  for i,line in enumerate(ls,1):
   if re.match(r"^[a-zA-Z][\w-]*:",line):item(i,line.split(":")[0],"config",sentence("Configure workflow "+line.split(":")[0]))
   elif (m:=re.match(r"^  (foundation|browser):$",line)):item(i,m[1],"config",sentence("Configure the "+m[1]+" CI job"))
   elif (m:=re.match(r"^      - (name|uses): (.+)$",line)):item(i,m[2],"config",sentence("CI step: "+m[2]))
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
 if not markers:markers=[{"line":1,"name":p,"kind":"declaration","node":None,"aliases":[],"comment":"Preserve the package description and declarations."}]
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
 primary,layer=ds.classify(p)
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
 manifest[p]={"primary":primary,"layer":layer,"layerEvidence":ds.LAYERS[layer][1],"members":sorted(members),"blocks":blocks,"sha":source[p]["sha"],"gitPath":gitpaths[p]}



# Source relationships and learning prerequisites.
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
# Canonical package names and pytest's explicitly imported sibling test module.
# Local module imports are resolved from the package hierarchy, not by unrelated
# method names. Wildcards resolve only uniquely declared public local names.
def modname(p):
 q=p.removesuffix(".py")
 if q.startswith("src/"):q=q[4:]
 if q.startswith("tests/"):q=q[6:]
 if q.endswith("/__init__"):q=q.removesuffix("/__init__")
 return q.replace("/",".")
modules={modname(p):p for p in trees}
def module_for(p,n):
 if not n.level:return n.module or ""
 pkg=modname(p).split(".") if p.endswith("/__init__.py") else modname(p).split(".")[:-1]
 return ".".join(pkg[:len(pkg)-n.level+1]+([n.module] if n.module else []))
def imports_for(p,tree):
 global_alias={};local=C.defaultdict(dict);stars=C.defaultdict(list)
 for n in ast.walk(tree):
  if not isinstance(n,(ast.Import,ast.ImportFrom)):continue
  a=lineids[p,n.lineno];isglobal=n in tree.body;table=global_alias if isglobal else local[a]
  for x in n.names:
   if isinstance(n,ast.ImportFrom):
    module=module_for(p,n);target=modules.get(module);symbol=x.name;alias=x.asname or x.name
    if symbol=="*":
     if target:
      stars[None if isglobal else a].append(target)
      edge(a,ids(target)[0],n.lineno,"Wildcard module import","Python AST / exact package path","medium")
      uncertain.append({"file":p,"line":n.lineno,"expression":module+".*","reason":"wildcard resolves only unique declared public symbols; imported/re-exported names not exhaustively resolved"})
     else:external.append({"file":p,"line":n.lineno,"module":module,"symbol":symbol})
     continue
    submodule=modules.get(module+"."+symbol)
    if target and (b:=symbols.get((target,symbol))):
     table[alias]=("symbol",target,symbol);edge(a,b,n.lineno,"Import")
    elif submodule:
     table[alias]=("module",submodule,"");edge(a,ids(submodule)[0],n.lineno,"Module import")
    elif target or module.startswith(("technical_writer","ui")):
     uncertain.append({"file":p,"line":n.lineno,"expression":module+"."+symbol,"reason":"local import symbol not indexed (e.g. empty package marker or re-export)"})
    else:external.append({"file":p,"line":n.lineno,"module":module,"symbol":symbol})
   else:
    target=modules.get(x.name);alias=x.asname or x.name.split(".")[0]
    if target and (x.asname or "." not in x.name):
     table[alias]=("module",target,"");edge(a,ids(target)[0],n.lineno,"Module import")
    elif target:
     edge(a,ids(target)[0],n.lineno,"Qualified module import")
     # The full dotted expression is resolved when it is used.
     table[x.name]=("module",target,"")
    else:external.append({"file":p,"line":n.lineno,"module":x.name})
 return global_alias,local,stars
aliasmaps={p:imports_for(p,t) for p,t in trees.items()}
def resolve(p,key,aliases,stars=()):
 if key in aliases:
  typ,q,n=aliases[key];return symbols.get((q,n)) if typ=="symbol" else None
 direct=symbols.get((p,key))
 if direct:return direct
 if key.startswith("_"):return None
 matches={symbols[q,key] for q in stars if (q,key) in symbols and "." not in key}
 return next(iter(matches)) if len(matches)==1 else None
def klass(p,key,aliases,stars=()):
 b=resolve(p,key,aliases,stars)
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
def annotation_class(p,n,aliases,stars=()):
 if isinstance(n,ast.Name):return klass(p,n.id,aliases,stars)
 if isinstance(n,ast.Attribute):
  if isinstance(n.value,ast.Name) and (alias:=aliases.get(n.value.id)) and alias[0]=="module":return klass(alias[1],n.attr,{})
 if isinstance(n,ast.BinOp) and isinstance(n.op,ast.BitOr):
  choices={annotation_class(p,v,aliases,stars) for v in (n.left,n.right)}-{None}
  return next(iter(choices)) if len(choices)==1 else None
 return None
def exprclass(p,n,aliases,bindings,stars=()):
 if isinstance(n,ast.Name):return bindings.get(n.id) or klass(p,n.id,aliases,stars)
 if isinstance(n,ast.Call):
  if isinstance(n.func,ast.Name):
   return klass(p,n.func.id,aliases,stars)
  if isinstance(n.func,ast.Attribute):
   # Explicit constructor factory calls on declared types (Pydantic validate,
   # gateway live/offline). Do not infer arbitrary methods' return types.
   cl=exprclass(p,n.func.value,aliases,bindings,stars)
   if cl and n.func.attr in ("model_validate","model_validate_json","offline","live"):return cl
 if isinstance(n,ast.Attribute):
  if isinstance(n.value,ast.Name) and (alias:=aliases.get(n.value.id)) and alias[0]=="module":
   return klass(alias[1],n.attr,{})
 return None
# Reviewed injected receivers, based on exact constructor call sites. Entries
# are interface types or consistent concrete types, not guessed same-name methods.
reviewed_fields={
 ("src/technical_writer/providers.py","ProviderGateway","ledger"):("src/technical_writer/budget.py","UsageLedger"),
 ("src/technical_writer/providers.py","ProviderGateway","roles"):("src/technical_writer/budget.py","RolePlan"),
 ("src/technical_writer/providers.py","ProviderGateway","approval"):("src/technical_writer/providers.py","LiveApproval"),
 ("src/technical_writer/providers.py","ProviderGateway","_evidence_registry"):("src/technical_writer/evidence.py","EvidenceRegistry"),
 ("src/technical_writer/providers.py","ProviderGateway","_models"):("src/technical_writer/providers.py","ModelTransport"),
 ("src/technical_writer/providers.py","ProviderGateway","_search"):("src/technical_writer/providers.py","SearchTransport"),
 ("src/technical_writer/budget.py","UsageLedger","pricing"):("src/technical_writer/budget.py","PriceBook"),
 ("ui/runtime.py","GraphObserver","job"):("ui/runtime.py","WorkspaceJob"),
 ("ui/runtime.py","GraphObserver","gateway"):("src/technical_writer/providers.py","ProviderGateway"),
 ("ui/runtime.py","WorkspaceJob","spec"):("ui/runtime.py","WorkspaceSpec"),
}
for (p,c,field),(q,typ) in reviewed_fields.items():
 assert (p,c) in class_nodes and (q,typ) in class_nodes
 assert any("self."+field in physical(p)[i-1] for i in range(first(class_nodes[p,c]),class_nodes[p,c].end_lineno+1)),(p,field)
def receiver_class(p,n,aliases,bindings,stars=()):
 if isinstance(n,ast.Attribute):
  owner=exprclass(p,n.value,aliases,bindings,stars)
  if owner and (*owner,n.attr) in reviewed_fields:return reviewed_fields[*owner,n.attr]
 return exprclass(p,n,aliases,bindings,stars)
for p,tree in trees.items():
 global_alias,local_alias,star_map=aliasmaps[p]
 preambles=[b for b in ids(p) if byid[b]["kind"]=="import" and byid[b]["start"]==1]
 for preamble in preambles:
  for target in ids(p):
   if target!=preamble:req(preamble,target,"Initial module import/documentation preamble before body")
 for b in ids(p):
  block=byid[b];root=node_byid[b];aliases={**global_alias,**local_alias[b]};stars=star_map[None]+star_map[b]
  for (q,cname),cn in class_nodes.items():
   if p==q and block["name"].startswith(cname+"."):
    req(I(p,cname),b,"Enclosing class header before body declaration")
  bindings={};locals_=set();owner=None
  if isinstance(root,(ast.FunctionDef,ast.AsyncFunctionDef)):
   owner=next(((p,c) for (q,c) in class_nodes if q==p and block["name"].startswith(c+".")),None)
   for arg in root.args.posonlyargs+root.args.args+root.args.kwonlyargs:
    locals_.add(arg.arg)
    if cl:=annotation_class(p,arg.annotation,aliases,stars):bindings[arg.arg]=cl
   for v in ast.walk(root):
    if isinstance(v,ast.Name) and isinstance(v.ctx,ast.Store):locals_.add(v.id)
    if isinstance(v,(ast.Assign,ast.AnnAssign)):
     cl=annotation_class(p,getattr(v,"annotation",None),aliases,stars) or exprclass(p,v.value,aliases,bindings,stars)
     if cl:
      for k in names_of(v):
       if k not in bindings:bindings[k]=cl
       elif bindings[k]!=cl:bindings[k]=None
   if owner:bindings.update(self=owner,cls=owner)
  for n in ast.walk(tree):
   l=getattr(n,"lineno",0)
   if not block["start"]<=l<=block["end"]:continue
   if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load) and (n.id not in locals_ or n.id in local_alias[b]):
    if target:=resolve(p,n.id,aliases,stars):edge(b,target,l,"Symbol reference")
   if isinstance(n,ast.Attribute):
    if isinstance(n.value,ast.Name):
     k=n.value.id;alias=aliases.get(k)
     if alias and alias[0]=="module" and k not in locals_:edge(b,symbols.get((alias[1],n.attr)),l,"Module member reference")
    alias=aliases.get(call_label(n.value))
    if alias and alias[0]=="module":edge(b,symbols.get((alias[1],n.attr)),l,"Qualified module member")
    # Do not resolve a variable shadowing a known imported class.
    if isinstance(n.value,ast.Name) and n.value.id in locals_ and n.value.id not in bindings:cl=None
    else:cl=receiver_class(p,n.value,aliases,bindings,stars)
    if target:=member(cl,n.attr):
     edge(b,target,l,"Typed member reference","Python AST / typed or reviewed injected receiver",
          "high" if isinstance(n.value,ast.Name) and n.value.id in ("self","cls") else "medium")
    elif cl and isinstance(n.ctx,ast.Load) and n.attr not in ("model_dump","model_validate","model_validate_json","model_fields","model_json_schema"):
     uncertain.append({"file":p,"line":l,"expression":short(call_label(n),160),"reason":"typed member not indexed (external, inherited or instance attribute)"})
   if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute):
    if not receiver_class(p,n.func.value,aliases,bindings,stars) and not (isinstance(n.func.value,ast.Name) and n.func.value.id in aliases):
     # Record dynamic dispatch candidates rather than guessing same-name calls.
     if n.func.attr in {"model","search","embed","reserve","finish","review","reset","freeze","inspect","complete","observe","invoke","execute_next","evaluate","snapshot","read_frozen","upsert","attribution","fingerprint","start","cancel","compile","add_node","add_edge","add_conditional_edges"}:
      uncertain.append({"file":p,"line":l,"expression":short(call_label(n.func),160),"reason":"unresolved dynamic/injected receiver or external framework; no name-only edge"})
# Hand-reviewed dynamic interfaces and artifact paths. Each link requires a
# literal source expression in the actual containing range.
S="src/technical_writer/"
for p,n,q,m,needle,kind in [
 ("providers","ProviderGateway._attempt","budget","UsageLedger.reserve","self.ledger.reserve","Ledger reservation"),
 ("providers","ProviderGateway._attempt","budget","UsageLedger.finish","self.ledger.finish","Ledger settlement"),
 ("providers","ProviderGateway.model","providers","ModelTransport.complete","self._models.complete","Injected model interface"),
 ("providers","ProviderGateway.search","providers","SearchTransport.search","self._search.search","Injected search interface"),
 ("providers","ProviderGateway.embed","embeddings","validate_batch","validate_batch(raw, request)","Embedding validation"),
 ("graph","compile_writer","providers","ProviderGateway.model","gateway.model(","Graph actor/critic/revision request"),
 ("graph","compile_writer","providers","ProviderGateway.search","gateway.search(","Graph search request"),
 ("memory","run_with_memory","graph","run_writer","run_writer(gateway","Writer execution"),
 ("memory","run_with_memory","memory_store","JsonLessonStore.upsert","store.upsert(","Acquisition store write"),
 ("memory","retrieve","providers","ProviderGateway.embed","gateway.embed(","Approved retrieval embedding"),
 ("judge","evaluate_case","providers","ProviderGateway.model","gateway.model(","Isolated independent judge request"),
 ("experiment","evaluate_run","memory","run_with_memory","run_with_memory(","Offline memory arm"),
 ("experiment","evaluate_run","judge","evaluate_case","evaluate_case(","Independent assessment"),
 ]:
 try:link(S+p+".py",n,S+q+".py",m,needle,kind,"medium")
 except ValueError as exc:raise ValueError("Review explicit relationship "+repr((p,n,q,m,needle))) from exc
for p,n,q,m,needle,kind in [
 ("ui/runtime.py","WorkspaceJob._execute",S+"memory.py","run_with_memory","ctx.run(run_with_memory","Actual graph and memory execution"),
 ("ui/runtime.py","GraphObserver.on_chain_end","ui/runtime.py","WorkspaceJob.observe","self.job.observe","Graph callback updates worker"),
 ("ui/views.py","_mutation",S+"memory_store.py","JsonLessonStore.review","store.review(","Explicit review action"),
 ("ui/views.py","_mutation",S+"memory_store.py","JsonLessonStore.reset","store.reset(","Confirmed reset"),
 ("ui/views.py","_mutation",S+"memory_store.py","JsonLessonStore.freeze","store.freeze(","Immutable freeze"),
 ]:link(p,n,q,m,needle,kind,"medium")

# Literal corpus paths and actual read sites. A data file is taught before its
# reader. Results artifacts remain excluded; link their actual producer to
# consumer with independently checked source expressions and record paths.
for p,n,q,needle in [
 (S+"fixtures.py","load_corpus","evals/corpus.jsonl","evals/corpus.jsonl"),
 (S+"graph_fixtures.py","load_graph_corpus","evals/graph-corpus.jsonl","evals/graph-corpus.jsonl"),
 (S+"judge.py","RUBRIC_SHA256","rubric.md","rubric.md"),
 ("baseline/preflight.py","verify_files","baseline/provenance.json","PROVENANCE.read_text"),
 ]:art(p,n,q,needle)
# Exact AST source string matches resolve paths when unique. A literal path is
# a static reference, not proof of file I/O. For generated outputs see below.
for p,t in trees.items():
 for n in ast.walk(t):
  if not isinstance(n,ast.Constant) or not isinstance(n.value,str):continue
  candidates=[q for q in raws if n.value==q or n.value==pathlib.PurePosixPath(q).name]
  if len(candidates)!=1:continue
  q=candidates[0];b=lineids[p,n.lineno]
  if p!=q:edge(b,ids(q)[0],n.lineno,"Source path literal","Exact AST string literal (not proof of read/write)","medium")
# Explicit registry pinned paths are declared as constants and read by loader.
for q,needle in [("evals/tasks.jsonl","tasks.jsonl"),("evals/manifest.json","manifest.json")]:
 a=next(b for b in ids(S+"registry.py") if findline(b,needle))
 edge(a,ids(q)[0],findline(a,needle),"Pinned corpus path","Reviewed exact path declaration")
 for block in ids(q):req(block,I(S+"registry.py","load_pinned_registry"),"Authored corpus data before validated load","procedural")
artifact_relations=[]
def artifact_pair(producer,pn,consumer,cn,filename,source_token,consumer_token):
 a,b=I(producer,pn),I(consumer,cn);la,lb=findline(a,source_token),findline(b,consumer_token)
 assert la and lb,(producer,pn,consumer,cn,filename)
 assert "results/"+filename in excluded,filename
 artifact_relations.append({"path":"results/"+filename,"producer":a,"producerLine":la,"producerEvidence":physical(producer)[la-1],
    "consumer":b,"consumerLine":lb,"consumerEvidence":physical(consumer)[lb-1],"relationship":"Artifact availability; generated data excluded as coordinate"})
 req(a,b,"Produce "+filename+" before the consumer/audit","procedural")
 # Actual consumer read has its own evidence; direction is consumer -> producer prerequisite,
 # not an assertion of runtime call.
 edge(b,a,lb,"Artifact availability","Reviewed producer and consumer source expressions","high")
artifact_pair("tools/probe_batch03.py","main","tools/audit_batch03.py","main","batch03-probe.json","batch03-probe.json","batch03-probe.json")
artifact_pair("tools/probe_batch04.py","main","tools/audit_batch04.py","main","batch04-probe.json","batch04-probe.json","batch04-probe.json")
artifact_pair("tools/probe_batch05.py","main","tools/audit_batch05.py","main","batch05-probe.json","batch05-probe.json","batch05-probe.json")
artifact_pair("tools/probe_batch06.py","main","ui/views.py","evaluation_view","batch06-results.json","batch06-results.json","batch06-results.json")
artifact_pair("tools/probe_batch07.py","main","tools/audit_batch07.py","main","batch07-probe.json","batch07-probe.json","batch07-probe.json")
# Workflow commands: real invocation lines (not on.push.path filters or comments).
workflow_links=[]
for l,s in enumerate(physical(WORKFLOW),1):
 if s.lstrip().startswith("#"):continue
 caller=lineids[WORKFLOW,l];targets=[]
 for m in re.finditer(r"(?:python|node)\s+(?:-m\s+)?([\w./-]+(?:\.py|\.cjs)|technical_writer\.preflight)\b",s):
  q=S+"preflight.py" if m[1]=="technical_writer.preflight" else m[1]
  if q=="preflight.py" and "cd baseline" in s:q="baseline/preflight.py"
  if q not in manifest:continue
  target=symbols.get((q,"entrypoint")) or symbols.get((q,"main")) or symbols.get((q,"run"))
  if not target:raise ValueError("No entrypoint for "+q)
  targets.append(target)
 if "pytest -q" in s:
  explicit=re.findall(r"(?<![=\w])(tests/[\w_]+\.py)",s)
  for q in explicit:
   if q in manifest:targets.append(ids(q)[0])
  # All suite invocations follow completed tests by separate constraints below.
 for target in sorted(set(targets)):
  edge(caller,target,l,"CI command target","Reviewed actual command, not a path filter","high")
  req(target,caller,"Introduce invoked implementation before CI step","procedural")
  workflow_links.append({"line":l,"target":target,"source":s})
# Document commands link to actual local entrypoints. Markdown is context,
# so a path literal is not elevated to a procedural requirement.
for p in raws:
 if not p.endswith(".md"):continue
 for l,s in enumerate(physical(p),1):
  for m in re.finditer(r"\b(?:python|streamlit\s+run)\s+([\w/]+\.py)\b",s):
   q=m[1]
   if q in trees:
    target=symbols.get((q,"entrypoint")) or symbols.get((q,"main")) or ids(q)[0]
    edge(lineids[p,l],target,l,"Documented command","Exact documented command target","high")
# Hard/explicit teaching constraints are distinct from static links. File
# creation precedes first block automatically; setup, class headers, tests,
# actual CI and artifact availability are independent prerequisites.
setup=[b for p in (".python-version",".gitignore",".env.example","pyproject.toml") for b in ids(p)]
for p in trees:
 if p.startswith("baseline/"):continue
 for a in setup:req(a,ids(p)[0],"Project environment and local configuration before Python modules","pedagogical")
for p in (".streamlit/config.toml","baseline/.python-version","baseline/pyproject.toml"):
 target="app.py" if p.startswith(".streamlit") else "baseline/preflight.py"
 for a in ids(p):req(a,ids(target)[0],"Local configuration before entrypoint","pedagogical")
# Selected complete functional prerequisites, verified against source. These
# constrain the consumer entry point rather than imposing whole-file ordering.
for p,n,q,m,reason in [
 ("registry","load_pinned_registry","providers","_verify_task","Pinned registry validation before provider admission"),
 ("rubric","score_mean","graph","score_stop","Score arithmetic before writer stop policy"),
 ("evidence","validate_query","providers","search_fingerprint","Query safety before search admission fingerprint"),
 ("budget","UsageLedger.reserve","providers","ProviderGateway._attempt","Pre-dispatch guard before provider attempt"),
 ("budget","UsageLedger.finish","providers","ProviderGateway._attempt","Usage reconciliation before provider attempt"),
 ("prompts","convert_output","providers","ProviderGateway.model","Structured output validation before model dispatch wrapper"),
 ("providers","ProviderGateway.model","graph","compile_writer","Admitted model wrapper before graph construction"),
 ("providers","ProviderGateway.search","graph","compile_writer","Admitted search wrapper before graph construction"),
 ("graph","compile_writer","graph","run_writer","Graph construction before graph invocation"),
 ("lesson_schema","validate_rule","lesson_extraction","extract_lessons","Rule validation before extraction"),
 ("lesson_extraction","extract_lessons","memory","run_with_memory","Extraction before learning orchestration"),
 ("memory_store","JsonLessonStore.upsert","memory","run_with_memory","Atomic lesson write before acquisition orchestration"),
 ("memory","retrieve","memory","run_with_memory","Relevant reviewed retrieval before memory orchestration"),
 ("judge","prepare_case","judge","evaluate_case","Blinded case before independent evaluation"),
 ("judge_contracts","validate_assessment","judge","evaluate_case","Assessment validation before evaluation"),
 ("experiment","evaluate_run","experiment","run_offline_experiment","Single-run records before scheduled experiment"),
 ("experiment","run_offline_experiment","experiment_metrics","summarize","Experiment producer before aggregate summary"),
 ("experiment_metrics","summarize","experiment_charts","write_charts","Summary semantics before plotting"),
 ("experiment_live","live_preflight","experiment_live","LiveExperimentSession.execute_next","Aggregate authorization before executing schedule"),
 ]:req(I(S+p+".py",n),I(S+q+".py",m),reason,"pedagogical")
req(I(S+"memory.py","run_with_memory"),I("ui/runtime.py","WorkspaceJob._execute"),"Real writer/memory run before local worker","pedagogical")
req(I("ui/runtime.py","WorkspaceJob._execute"),I("ui/views.py","result_view"),"Validated worker result before presentation","pedagogical")
req(I("ui/views.py","result_view"),ids("app.py")[-1],"Result rendering before UI dispatch","pedagogical")
# Tests depend on exact imported production symbols where mapped. Their
# import groups are loaded first; force only production references in the
# test/probe itself, not false test-to-production runtime order.
for e in list(edges.values()):
 a,b=e["from"],e["to"];p,q=byid[a]["path"],byid[b]["path"]
 if p.startswith("tests/") and q.startswith(("src/technical_writer/","ui/")):
  req(b,a,"Implementation before its source-referencing test","pedagogical")
# All actual test/probe targets before the CI orchestration block that invokes
# them. Workflows are not runtime graphs; only command spans become edges.
ci_exec=[b for b in ids(WORKFLOW) if ("Run offline regressions" in byid[b]["name"] or "Exercise the loopback" in byid[b]["name"])]
assert len(ci_exec)==2,ci_exec
for b in ci_exec:
 for p in sorted(manifest):
  if p.startswith(("tests/","tools/")) and p.endswith((".py",".cjs")):
   for a in ids(p):req(a,b,"Verification implementation before CI orchestration","procedural")
# Audit/normalize unique unresolved/external sites; preserve evidence.
uncertain=list({(x["file"],x["line"],x["expression"],x["reason"]):x for x in uncertain}.values())
external=list({compact(x):x for x in external}.values())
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
 return (2 if layer=="Documentation" else 1 if p.startswith("tests/") or p=="tools/browser_batch07.cjs" else 3 if p==WORKFLOW else 0,domain_order[x["domain"]],p,x["start"])
ready={b for b,k in indegree.items() if k==0};plan=[];last=None
while ready:
 best=min(ready,key=priority)
 # Prefer same physical file within comparable broad phase; dependencies win.
 local=[b for b in ready if byid[b]["path"]==last and priority(b)[:2]==priority(best)[:2]]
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
 name=("Verification tests" if byid[b]["path"].startswith("tests/") else "Documentation and local use" if manifest[byid[b]["path"]]["layer"]=="Documentation" else section[byid[b]["domain"]])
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
full_audit={"revision":PIN,"audit":audit,"constraints":list(constraints.values()),"cycles":cycles,"cycleDeferred":deferred,"unresolved":uncertain,"externalImports":external,"groups":grouped,"mixedRanges":mixed,"artifactRelations":artifact_relations,"workflowTargets":workflow_links,"reviewedReceiverFields":[{"file":p,"class":c,"field":f,"targetFile":q,"targetClass":t} for (p,c,f),(q,t) in reviewed_fields.items()]}
(OUT/"dependency-audit.json.gz").write_bytes(gzip.compress((compact(full_audit)+"\n").encode(),compresslevel=9,mtime=0))
jwrite("dependency-summary.json",{"revision":PIN,"audit":audit,"fullAudit":"dependency-audit.json.gz","sha256":sha((OUT/"dependency-audit.json.gz").read_bytes())})
# First actual Day 06 IDE: there is no older published Day 06 replay to migrate.
# Version and revision are validated; unrelated or obsolete state is rejected.
meta={"id":"self-critiquing-writer","name":"Self-Critiquing Technical Writer","revision":PIN,"replayVersion":1,
 "orderKind":"Reconstructed dependency-informed learning replay; not runtime or commit chronology",
 "palette":{d:v[2] for d,v in ds.DOMAINS.items()},"domainTitles":{d:v[0] for d,v in ds.DOMAINS.items()},
 "descriptions":{d:v[1] for d,v in ds.DOMAINS.items()},"layerPalette":{d:v[0] for d,v in ds.LAYERS.items() if layers[d] or d=="Other"},
 "layerDescriptions":{d:v[1] for d,v in ds.LAYERS.items()},"sections":ds.SECTIONS,"manifest":{},"edges":[],
 "phases":phases,"events":events,"audit":{k:v for k,v in audit.items() if k not in ("residualEdges","excluded","unreadable")}}
write("project-data.js","window.WRITER_DATA="+compact(meta)+";\nwindow.WRITER_SOURCE_PARTS={};\n")
assets=["project-data.js"]
def chunks(values,limit=78000):
 group=[];size=0
 for x in values:
  sz=len(compact(x).encode())+2
  if group and size+sz>limit:yield group;group=[];size=0
  group.append(x);size+=sz
 if group:yield group
for stem,obj,target in [("source",source,"window.WRITER_SOURCE_PARTS"),("manifest",manifest,"window.WRITER_DATA.manifest")]:
 for i,group in enumerate(chunks(list(obj.items())),1):
  n=f"{stem}-{i:02d}.js";write(n,"Object.assign("+target+","+compact(dict(group))+");\n");assets.append(n)
for i,group in enumerate(chunks(list(edges.values())),1):
 n=f"edges-{i:02d}.js";write(n,"window.WRITER_DATA.edges.push(..."+compact(group)+");\n");assets.append(n)
version="v1-"+PIN[:12]
assets.append("code-ide.js")
jwrite("assets.json",{"revision":PIN,"version":version,"scripts":assets})
template=(HERE/"index.template.html").read_text()
write("index.html",template.replace("{{SCRIPT_TAGS}}","".join(f'<script src="{n}?v={version}"></script>' for n in assets)))

# Full actual Git metadata and changed paths through the pinned revision.
history=[]
log=git("log","--reverse","--format=%H%x00%aI%x00%cI%x00%an%x00%s",PIN,"--","self-critiquing-writer/",WORKFLOW).decode().splitlines()
for line in log:
 h,author_date,commit_date,author,msg=line.split("\0")
 changed=git("diff-tree","--root","--no-commit-id","--name-status","-r",h,"--","self-critiquing-writer/",WORKFLOW).decode().splitlines()
 history.append({"commit":h,"authored":author_date,"committed":commit_date,"author":author,"message":msg,"paths":changed})
assert history[0]["commit"]=="2fa3c20a08134046686ddbcf9a358639c09c500a" and history[-1]["commit"]==PIN
jwrite("authored-history.json",{"revision":PIN,"commits":history,"scope":"All reachable Day 06 path commits from the initial project plan through Batch 07, including the actual CI workflow. Actual Git metadata and changed paths; not within-commit authoring order."})
history_notes=[
 "Initial tree: project plan only. Teach the reviewed benchmark and baseline as a deliberate scope, not an arbitrary application.",
 "Foundation introduced the archived Reflection/Reflexion materials, isolated preflight, task registry, locks, rubric and tests. These form the setup/task learning foundation.",
 "Contracts, provider gateway, evidence and metering arrived before the writer graph. Teach exact-admission and data validation before any graph node dispatch.",
 "Actual conditional graph, fixture supplemental corpus and stopping tests arrived after the contracts; teach search/draft/critic/revision orchestration only after the gateway.",
 "Memory schema, extraction, embedding and store added a distinct persistent layer. Teach store and reviewed retrieval before acquisition/held-out orchestration.",
 "Independent judge and human calibration were introduced separately from in-loop critique. Teach blinded case and assessment validation independently of writer stop logic.",
 "Experiment harness added source pins, scheduled normal/forced runs, memory ablation and metrics. Teach producer before aggregation and artifact readers; the plan hashes its tests, creating a source-reference cycle that cannot also make every test prerequisite literal.",
 "Local Streamlit UI and browser tests arrived last; actual graph callbacks, safe rendering and worker controls consume the already validated pipeline. UI report reads prior generated Batch 06 results, not a new provider measurement."
]
assert len(history_notes)==len(history)
hnotes=["# Day 06 — history-informed replay audit","",f"Pin: `{PIN}`. Reviewed the actual changed-path inventory for every reachable Day 06 path commit and current source definitions, including the initial tree and all seven implementation milestones. No claim to have reviewed every within-commit historical diff or the exact authoring sequence. Original archive is separate and remains unmodified.",""]
for c,note in zip(history,history_notes):
 hnotes.extend([f"## {c['commit'][:12]} — {c['message']}",f"Authored {c['authored']}; committed {c['committed']}; {len(c['paths'])} changed project/workflow paths.",note,"","Changed paths:","",*["- `"+p.replace("\t"," ")+"`" for p in c["paths"]],""])
hnotes+=["## Ordering implications","", "Hard constraints are derived separately from source references: setup and preambles, enclosing classes, validated gateway and memory/judge boundaries, actual producer/consumer relationships, test dependencies, and CI commands. Direction of a source reference is not the execution order. History is a separate factual view; see authored-history.json. No prior Day 06 Coordinate IDE existed at this pin, so no legacy prefix migration is applicable."]
write("history-audit.md","\n".join(hnotes)+"\n")

# Coverage: source path, exact ranges and per-block domain/step assignments.
linesout=["# Day 06 — source coverage and dependency audit","",f"Application pin: [{PIN}](https://github.com/sabareeshrao/Coordinates-of-Project/tree/{PIN}/self-critiquing-writer/project). Reconstructed educational replay; **not chronological authoring or runtime execution**.","",
 f"- {audit['tracked']} tracked files including the project plan/handoffs and actual CI; {audit['files']} indexed; {len(excluded)} excluded; {len(unreadable)} unreadable.",
 f"- {audit['blocks']} source coordinates + {audit['files']} empty file creations = **{audit['steps']} replay events**; {len(counts)} populated domains; {len(mixed)} mixed files.",
 f"- {lines} mapped physical lines, {nonblank}/{nonblank} nonblank lines; no overlap or unmapped included ranges.",
 f"- {len(edges)} directed source-reference pairs; {len(constraints)} separate hard prerequisites; before source-path order: {audit['beforeStaticViolations']} static / {audit['beforeHardViolations']} hard violations; after: {len(residual)} static exceptions / 0 hard violations.",
 f"- {len(cycles)} combined strongly connected components; {len(deferred)} static pairs deferred to preserve hard constraints; {audit['fileSwitches']} block-level file switches (not an optimum).",
 f"- {len(uncertain)} unresolved typed/dynamic/wildcard reference sites, {len(external)} external import sites; see full compressed audit. No complete dynamic call graph.","","## Domains","","| ID / title | Blocks | Primary files | Member files | Responsibility |","|---|---:|---:|---:|---|"]
for d,c in counts.items():
 title,desc,_=ds.DOMAINS[d];linesout.append(f"| {d} / {title} | {c['blocks']} | {c['primary']} | {c['members']} | {desc} |")
linesout+=["","Educational assignments, not official package names. Primary files sum to indexed files, overlapping member counts are intentional. File technical layer is independent of node color.","","## Technical layers","","| Layer | Files | Evidence |","|---|---:|---|"]
for l,n in layers.items():linesout.append(f"| {l} | {n} | {ds.LAYERS[l][1]} |")
linesout+=["",f"Block kinds: {dict(kinds)}.","","## Extraction and grouping","",
 "Python uses AST module import groups, class headers, contiguous same-class fields, individual methods/functions/tests with decorators, top-level declarations or meaningful compound statements. Nested definitions stay within the enclosing source block (the compiled LangGraph is one function, not duplicated per node). Same-line statements merge. Exact comments/whitespace attach to adjacent blocks. JSON uses standard decoder spans; JSONL groups consecutive five authored records within acquisition or held-out split and retains exact IDs. Markdown headings outside code fences, TOML sections, YAML workflow job/step headers, the reviewed browser JavaScript top-level function/declaration starts and simple text settings are conservative, explicitly labeled line-aware fallbacks. No JavaScript compiler or YAML semantic resolver is claimed; all included bytes are embedded exactly. Full audit lists original record IDs, unresolved expressions, static evidence, workflow targets, hard pairs and mixed-domain assignments. Positions are allocated deterministically independent of replay; intentional overview compact/expanded transitions change cluster sizes/positions.",
 "Relative package imports, explicit aliases, uniquely declared wildcard names, typed receivers, inherited local members and reviewed injection sites resolve source-supported links. Unknown dynamic dispatch or external symbols are recorded, not guessed. Artifact producer/consumer prerequisites use actual expression or command evidence; generated outputs are excluded from coordinates. The CI file retains its original repository-relative path; all other indexed paths are project-relative.","","## Exclusions (exact pinned access)",""]
for row in inventory:
 if row["status"]!="included":
  linesout.append(f"- [{row['path']}](https://github.com/sabareeshrao/Coordinates-of-Project/blob/{PIN}/{row['gitPath']}): {row['reason']}")
linesout+=["","Ignored private credentials, runtime memory, venvs and caches were not tracked; no untracked input is embedded. The archived upstream source is preserved and separately accessible; only the enhanced app plus its baseline wrapper and provenance are indexed.","",
 "## Complete exact range, primary/member and replay inventory",""]
for p,f in manifest.items():
 linesout.extend([f"### {p}",f"Blob `{f['sha']}`; primary **{f['primary']}**; layer **{f['layer']}**; members {', '.join(f['members'])}; creation step **{pos['file:'+p]}**.","","| Lines | Event | Kind | Symbol | Domain |","|---|---:|---|---|---|"])
 for b in f["blocks"]:
  name=b["name"].replace("|","\\|");linesout.append(f"| {b['start']}–{b['end']} | {pos[sid(p,b['start'],b['end'])]} | {b['kind']} | {name} | {b['domain']} |")
 linesout.append("")
linesout+=["## Residual static ordering exceptions","","All hard constraints are satisfied; static pairs that cannot precede their consumer in the acyclic learning order retain their original evidence and appear in the dependency audit.",""]
for e in residual:linesout.append(f"- `{e['from']}` (step {pos[e['from']]}) → `{e['to']}` (step {pos[e['to']]}); {e['kind']}; {e['evidence']}; {e['learningDirection']}.")
linesout+=["","The experiment source-pin function references its own experiment test file while that test requires experiment implementation; the dependency is retained as a literal source pin, not a runtime call.","","## Learning phase runs","","Every file creation is a separate event immediately before its earliest block. First Day 06 IDE: no legacy replay exists; current revision is persisted and incompatible sessions rejected.",""]
for phase in phases:linesout.append(f"- {pos[phase['ids'][0]]}–{pos[phase['ids'][-1]]}: {phase['name']} ({len(phase['ids'])} blocks)")
write("coverage.md","\n".join(linesout)+"\n")

# Learner-facing coverage/history pages. Detailed machine artifacts stay available.
def esc(s):return html.escape(str(s))
style="<style>body{font:15px system-ui;background:#1e1f22;color:#e1e1e1;max-width:1100px;margin:24px auto;padding:0 18px}a{color:#8eb5ff}table{width:100%;border-collapse:collapse;margin:15px 0}th,td{padding:8px;text-align:left;border-bottom:1px solid #41444a;vertical-align:top}th{color:#b6c4de}code{color:#e2c585;overflow-wrap:anywhere}details{padding:10px;border-bottom:1px solid #41444a}summary{cursor:pointer}h1{font-size:24px}h2{font-size:18px}</style>"
head="<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
h=[head,"<title>Day 06 · Source coverage</title>",style,"<h1>Self-Critiquing Technical Writer — Coverage</h1><p><a href='index.html'>Open coordinate IDE</a> · <a href='history.html'>Git history</a> · <a href='dependency-summary.json'>Dependency summary</a> · <a href='dependency-audit.json.gz'>Full audit (gzip JSON)</a> · <a href='coverage.md'>Complete source audit</a></p>",
 f"<p>Application revision <code>{PIN}</code>. Educational replay, not runtime or original chronology.</p><ul>"]
for line in linesout[4:10]:h.append("<li>"+esc(line.lstrip("- "))+"</li>")
h.append("</ul><h2>Functional domains</h2><table><tr><th>Responsibility</th><th>Coordinates</th><th>Primary files</th><th>Member files</th></tr>")
for d,c in counts.items():h.append(f"<tr><td style='color:{ds.DOMAINS[d][2]}'>{esc(ds.DOMAINS[d][0])}<br><span style='color:#b6bcc6'>{esc(ds.DOMAINS[d][1])}</span></td><td>{c['blocks']}</td><td>{c['primary']}</td><td>{c['members']}</td></tr>")
h.append("</table><h2>Exact source ranges and replay positions</h2>")
for p,f in manifest.items():
 h.append(f"<details><summary>{esc(p)} · {len(f['blocks'])} blocks · step {pos['file:'+p]} creates file</summary><p>Primary: {esc(ds.DOMAINS[f['primary']][0])} · {esc(f['layer'])} · <a href='https://github.com/sabareeshrao/Coordinates-of-Project/blob/{PIN}/{esc(f['gitPath'])}'>Pinned source</a></p><table><tr><th>Lines</th><th>Step</th><th>Symbol</th><th>Domain</th></tr>")
 for b in f["blocks"]:h.append(f"<tr><td>{b['start']}–{b['end']}</td><td>{pos[sid(p,b['start'],b['end'])]}</td><td>{esc(b['name'])}</td><td>{esc(ds.DOMAINS[b['domain']][0])}</td></tr>")
 h.append("</table></details>")
h.append("<h2>Exclusions and limitations</h2><ul>")
for row in inventory:
 if row["status"]!="included":h.append(f"<li><a href='https://github.com/sabareeshrao/Coordinates-of-Project/blob/{PIN}/{esc(row['gitPath'])}'>{esc(row['path'])}</a> — {esc(row['reason'])}</li>")
h.append("</ul><p>Static links are not runtime traces. Offline scores are scripted; provider execution and human calibration remain Pending.</p></html>")
write("coverage.html","".join(h))
h=[head,"<title>Day 06 · Git history</title>",style,"<h1>Actual authored history</h1><p><a href='index.html'>Open coordinate IDE</a> · <a href='history-audit.md'>History audit</a> · <a href='authored-history.json'>Commit metadata</a></p><p>Actual commit dates and changed paths, not the authoring order of individual blocks. Learning replay is independently reconstructed.</p><table><tr><th>Commit</th><th>Authored date</th><th>Message</th><th>Changed paths</th></tr>"]
for c,note in zip(history,history_notes):
 h.append(f"<tr><td><a href='https://github.com/sabareeshrao/Coordinates-of-Project/commit/{c['commit']}'>{c['commit'][:12]}</a></td><td>{esc(c['authored'])}</td><td>{esc(c['message'])}<p>{esc(note)}</p></td><td>{len(c['paths'])}</td></tr>")
h.append("</table></html>");write("history.html","".join(h))
print(json.dumps({k:v for k,v in audit.items() if k not in ("counts","layers","residualEdges","excluded","unreadable")},indent=2))
