"""Generate a provisional Coordinate IDE using pinned tracked application sources.

Pass a project directory from the pinned revision, revision SHA and output dir.
The parser uses Python AST for declarations and conservative static references.
The source inventory and all constraints are recorded in the coverage report.
"""
import ast, collections, hashlib, html, json, pathlib, re, sys
root=pathlib.Path(sys.argv[1]); revision=sys.argv[2]; out=pathlib.Path(sys.argv[3])
domains={
"Project setup": "Package dependencies, defaults and ignored local artifacts.",
"Dataset setup": "Obtain and verify the exact public Chinook data snapshot.",
"Read-only database": "SQLite access, metadata and write-protection checks.",
"Benchmark questions": "Human-authored reference questions and gold queries.",
"Baseline verification": "Preserve and compare the isolated upstream baseline.",
"Data contracts": "Typed graph state and structured responses.",
"Business glossary": "Verified business definitions and phrase matching.",
"Schema linking": "Discover allowed columns and select join paths and context.",
"Model integration": "Construct prompts and validate provider outputs.",
"SQL drafting": "Prepare authorized context and create unexecuted SQL candidates.",
"SQL validation": "Inspect the SQL AST and enforce the approved grammar and scope.",
"Safe execution": "Enforce authorization, deadlines, read-only mode and output bounds.",
"Correction workflow": "Route through guardrails and bounded correction.",
"Runtime and diagnostics": "Command-line entrypoints, safe summaries and trial runs.",
"Evaluation": "Review the gold queries and draft diagnostics.",
"Automated tests": "Cross-cutting verification and test scaffolding.",
"Ambiguity handling": "Resolve ambiguous business requests with focused clarification.",
"Result presentation": "Preserve actual query values and produce bounded, grounded summaries.",
"Charts": "Recommend and render charts from validated rows.",
"Query service": "Orchestrate the guarded graph and public response.",
"API and authentication": "Validate API requests, authenticate and limit input.",
"Streamlit interface": "Send authenticated requests and display response data."}
colors=['#65c9a8','#f6aa82','#8da7e7','#e6bd72','#b9a5d6','#67c9de','#75d2a5','#a6d576','#df95b6','#f3c76b','#8bc9e5','#73d6c9','#f28e86','#a3b5f2','#e8a4c0','#ffab86','#eabb9b','#88cfbf','#9caff5','#c6e27e','#e39cd7','#b7d4f0']
layers={"Configuration":"#e6bd72","Data":"#b9a5d6","Contracts":"#8da7e7","Providers":"#bc93d8","Storage":"#75c2a5","Workflow":"#d4b4f1","Validation":"#8bc9e5","Runtime":"#f2b17e","Evaluation":"#c4addb","Testing":"#fa8d7d","Interface":"#a3d5ef","Presentation":"#a6d576"}
files={
'.gitignore':('Project setup','Configuration'),'.python-version':('Project setup','Configuration'),'.env.example':('Project setup','Configuration'),'pyproject.toml':('Project setup','Configuration'),
'data/source.json':('Dataset setup','Data'),'download.py':('Dataset setup','Storage'),'db.py':('Read-only database','Storage'),
'data/baseline-provenance.json':('Baseline verification','Data'),'verify_baseline.py':('Baseline verification','Evaluation'),'baseline_run.py':('Baseline verification','Evaluation'),
'evals/sql_eval.jsonl':('Benchmark questions','Data'),'run_gold.py':('Evaluation','Evaluation'),
'contracts.py':('Data contracts','Contracts'),'glossary.yaml':('Business glossary','Data'),'glossary.py':('Business glossary','Validation'),
'schema_context.py':('Schema linking','Storage'),'model_client.py':('Model integration','Providers'),'draft_graph.py':('SQL drafting','Workflow'),'draft_run.py':('Runtime and diagnostics','Runtime'),'evaluate_drafts.py':('Evaluation','Evaluation'),
'sql_policy.py':('SQL validation','Validation'),'safe_executor.py':('Safe execution','Storage'),'agent_graph.py':('Correction workflow','Workflow'),'agent_run.py':('Runtime and diagnostics','Runtime'),'correction_probe.py':('Correction workflow','Evaluation'),
'ambiguity.py':('Ambiguity handling','Validation'),'api_models.py':('Data contracts','Contracts'),'result_frame.py':('Result presentation','Presentation'),'presenter.py':('Result presentation','Presentation'),'charts.py':('Charts','Presentation'),'query_service.py':('Query service','Workflow'),'api.py':('API and authentication','Interface'),'ui_client.py':('Streamlit interface','Interface'),'streamlit_app.py':('Streamlit interface','Interface')}
for p in sorted(root.glob('tests/*.py')):files[str(p.relative_to(root))]=('Automated tests','Testing')
def role(p,name,default):
    n=name.lower()
    if p=='db.py' and any(x in n for x in ('sha256','verify_snapshot','inspect_snapshot')):return 'Dataset setup'
    if p=='safe_executor.py' and ('validate_candidate' in n or 'compile_query' in n):return 'SQL validation'
    if p=='agent_graph.py' and 'summarize' in n:return 'Runtime and diagnostics'
    if p.startswith('tests/') and n.startswith('test_'):
        rules=[('Ambiguity handling',('ambiguity','ambiguous','clarification')),('Charts',('chart',)),('Result presentation',('frame','present','truncation','empty_result','numeric','null')),('API and authentication',('api','authentication','auth','health','body','key','http')),('Streamlit interface',('streamlit','ui_client','redirect')),('Query service',('query_service','service')),('Baseline verification',('baseline',)),('Benchmark questions',('benchmark_inventory',)),('Evaluation',('gold','revenue_demo','revenue_consistency','parse_diagnostic','parse_only','live_probe')),('Business glossary',('glossary','synonym','overlapping','revenue_metric')),('Dataset setup',('snapshot','offline_install','offline_copy','missing_db')),('Schema linking',('schema','table_selection','catalog','scope','date_context','semantic_necessary','projection','sample','unknown_selection')),('Correction workflow',('correction','retry','clarification','timeout_is_terminal','policy_block_after')),('SQL validation',('policy_rejections','parser','quoting','limit_rewritten','raw_sql','statements','policy_block','resolution')),('Safe execution',('authorizer','executor','progress_handler','deadline','byte_cap','primary_database_readonly')),('Read-only database',('readonly','mode_ro')),('Model integration',('provider','model_output','pydantic','malformed_selection','generation_prompt','bypassed')),('SQL drafting',('draft','selection','generation','question','ambiguities','unexecuted','easy_case'))]
        for d,terms in rules:
            if any(x in n for x in terms):return d
    return default
manifest={};sources={};nodes={};symbols={};imports={};headers={};blockpaths={}
def ident(p,b):return f"{p}#L{b['start']}-L{b['end']}"
def doc(node,name):
    ds=ast.get_docstring(node) if isinstance(node,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)) else None
    if ds:return ds.splitlines()[0][:150]
    if name.startswith('test_'):return 'Tests '+name[5:].replace('_',' ')+'.'
    return ('Defines '+name.replace('_',' ')+'.') if not name.startswith('Imports') else 'Imports libraries and local project symbols.'
def start(n):return min([n.lineno]+[x.lineno for x in getattr(n,'decorator_list',[])])
def targetnames(n):
    ts=n.targets if isinstance(n,ast.Assign) else [n.target] if isinstance(n,(ast.AnnAssign,ast.AugAssign)) else []
    return [x.id for t in ts for x in ast.walk(t) if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Store)]
for p,(default,layer) in files.items():
    raw=(root/p).read_bytes();s=raw.decode('utf-8');ls=s.split('\n');last=len(ls)-(not ls[-1])
    sources[p]={'text':s,'sha':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()}
    bs=[];parts=[];symbols[p]={};imports[p]={}
    if p.endswith('.py'):
        mod=ast.parse(s)
        for n in mod.body:
            if isinstance(n,(ast.Import,ast.ImportFrom)):
                if parts and parts[-1][2]=='import':parts[-1][4].append(n)
                else:parts.append([start(n),'Imports','import',None,[n]])
                continue
            if isinstance(n,ast.ClassDef):
                methods=[m for m in n.body if isinstance(m,(ast.FunctionDef,ast.AsyncFunctionDef))]
                if methods:
                    h=[n]+[m for m in n.body if m not in methods]
                    parts.append([start(n),n.name,'type',n,h])
                    for m in methods:parts.append([start(m),n.name+'.'+m.name,'method',m,[m]])
                else:parts.append([start(n),n.name,'type',n,[n]])
            elif isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):parts.append([start(n),n.name,'method',n,[n]])
            else:
                ns=targetnames(n)
                name=', '.join(ns) if ns else ('Module documentation' if isinstance(n,ast.Expr) and isinstance(n.value,ast.Constant) and isinstance(n.value.value,str) else 'Execution guard' if isinstance(n,ast.If) else type(n).__name__)
                parts.append([start(n),name,'declaration',n,[n]])
    elif p.endswith('.jsonl'):
        for i,line in enumerate(ls,1):
            if line.strip():
                a=json.loads(line);parts.append([i,a['id'],'config',None,[]])
    elif p.endswith('.yaml'):
        for i,line in enumerate(ls,1):
            if i==1 or re.match(r'^  - id: ',line):parts.append([i,line.split(':',1)[1].strip() if i!=1 else 'Glossary version','config',None,[]])
    elif p.endswith('.toml'):
        for i,line in enumerate(ls,1):
            if re.match(r'^\[.+\]$',line):parts.append([i,line.strip('[]'),'config',None,[]])
    else:parts=[[1,pathlib.Path(p).name,'config',None,[]]]
    for i,(st,n,k,node,ns) in enumerate(parts):
        b={'start':1 if i==0 else st,'end':parts[i+1][0]-1 if i+1<len(parts) else last,'name':n,'kind':k,'domain':role(p,n,default),'comment':doc(node,n) if node is not None or k=='import' else ('Defines benchmark case '+n+'.' if p.endswith('.jsonl') else 'Defines '+n+' settings or data.')}
        if b['start']>b['end']:raise ValueError((p,b))
        bid=ident(p,b);bs.append(b);nodes[bid]=(p,b,ns);blockpaths[bid]=p
        if node is not None and isinstance(node,(ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)) and '.' not in n:symbols[p][n]=bid
        if node is not None:
            for sym in targetnames(node):symbols[p][sym]=bid
        if k=='import':
            for a in ns:
                if isinstance(a,ast.ImportFrom) and not a.level and a.module:
                    for al in a.names:imports[p][al.asname or al.name]=(a.module+'.py',al.name,bid,a.lineno)
        if k=='type':headers[(p,n)]=bid
    primary=default if any(b['domain']==default for b in bs) else collections.Counter(b['domain'] for b in bs).most_common(1)[0][0]
    manifest[p]={'primary':primary,'layer':layer,'blocks':bs}
edges={};constraints={}
def edge(a,b,line,kind,sym):
    if a!=b and (a,b) not in edges:
        p,bb,_=nodes[a];q,bc,_=nodes[b]
        edges[a,b]={'from':a,'to':b,'kind':kind,'evidence':f"{p}:{line} ({sym}) → {q}:L{bc['start']}–L{bc['end']} ({bc['name']})",'confidence':'conservative','extractionMethod':'Python AST explicit import or unambiguous module reference'}
def req(a,b,reason):
    if a!=b:constraints[a,b]={'before':a,'after':b,'reason':reason}
for p,f in manifest.items():
    bs=f['blocks']; ids=[ident(p,b) for b in bs];pre=[ident(p,b) for b in bs if b['kind']=='import']
    for bid,b in zip(ids,bs):
        for a in pre:req(a,bid,'File import preamble before subsequent declarations')
        if b['kind']=='method' and '.' in b['name']:
            req(headers[(p,b['name'].split('.')[0])],bid,'Enclosing class header before method')
    for a,c in zip(pre,pre[1:]):req(a,c,'Import group source order')
    for sym,(q,name,bid,line) in imports[p].items():
        if name in symbols.get(q,{}):edge(bid,symbols[q][name],line,'Explicit import',name)
# Direct references to imported or top-level definitions; no bare cross-file token matching.
for bid,(p,b,ns) in nodes.items():
    if b['kind']=='import':continue
    # For class header, exclude the method bodies that have their own distinct blocks.
    walk=[]
    for node in ns:
        walk.extend(x for x in ast.walk(node) if hasattr(x,'lineno') and b['start']<=x.lineno<=b['end'])
    bound={x.id for x in walk if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Store)}
    bound.update(x.arg for x in walk if isinstance(x,ast.arg))
    for x in walk:
        if not isinstance(x,ast.Name) or not isinstance(x.ctx,ast.Load) or x.id in bound:continue
        if x.id in imports[p]:
            q,name,imp,_=imports[p][x.id]; dest=symbols.get(q,{}).get(name)
            if dest:edge(bid,dest,x.lineno,'Imported symbol reference',x.id)
        elif x.id in symbols[p]:
            edge(bid,symbols[p][x.id],x.lineno,'Local module reference',x.id)
# Avoid mutual constraints from multiple preambles.
constraints={key:v for key,v in constraints.items() if not (nodes[key[0]][1]['kind']=='import' and nodes[key[1]][1]['kind']=='import' and nodes[key[0]][1]['start']>nodes[key[1]][1]['start'])}
# Explicit verifiable data input prerequisites.
for before,after in [('data/source.json','db.py'),('data/baseline-provenance.json','verify_baseline.py'),('evals/sql_eval.jsonl','run_gold.py'),('glossary.yaml','glossary.py')]:
    req(ident(before,manifest[before]['blocks'][-1]),ident(after,manifest[after]['blocks'][0]),'Tracked configuration/data before its consuming module')
ids=list(nodes);rank={x:i for i,x in enumerate(ids)}; done=set();order=[]; residual=[]
hard=collections.defaultdict(set); soft=collections.defaultdict(set)
for a,b in constraints:hard[b].add(a)
for a,b in edges:soft[a].add(b)
while len(order)<len(ids):
    ready=[x for x in ids if x not in done and hard[x]<=done and soft[x]<=done]
    if not ready:
        ready=[x for x in ids if x not in done and hard[x]<=done]
        if not ready:raise RuntimeError('Hard prerequisite cycle')
        # Keep real references; report precisely which cyclic references cannot precede callers.
        ready.sort(key=lambda x:(len(soft[x]-done),rank[x]))
        for y in soft[ready[0]]-done:residual.append(edges[ready[0],y])
    x=ready[0];done.add(x);order.append(x)
events=[];phases=[];opened=set()
for x in order:
    p,b,_=nodes[x]
    if p not in opened:events.append('file:'+p);opened.add(p)
    events.append(x); name=b['domain']
    if not phases or phases[-1]['name']!=name:phases.append({'name':name,'ids':[]})
    phases[-1]['ids'].append(x)
counts={d:{'blocks':sum(b['domain']==d for _,b,_ in nodes.values()),'primary':sum(f['primary']==d for f in manifest.values()),'members':sum(f['primary']==d or any(b['domain']==d for b in f['blocks']) for f in manifest.values())} for d in domains}
counts={d:v for d,v in counts.items() if v['blocks']}
palette={d:c for d,c in zip(domains,colors) if d in counts}
groups=[('Foundations',['Project setup','Dataset setup','Read-only database','Benchmark questions','Baseline verification']),('Schema and generation',['Data contracts','Business glossary','Schema linking','Model integration','SQL drafting']),('Guardrails and workflow',['SQL validation','Safe execution','Correction workflow']),('Presentation and interface',['Ambiguity handling','Result presentation','Charts','Query service','API and authentication','Streamlit interface']),('Runtime and verification',['Runtime and diagnostics','Evaluation','Automated tests'])]
sections=[[g,[d for d in ds if d in counts]] for g,ds in groups]
excluded=[str(p.relative_to(root)) for p in sorted(root.rglob('*')) if p.is_file() and str(p.relative_to(root)) not in files]
if 'uv.lock' not in excluded:excluded.append('uv.lock')
pos={x:i for i,x in enumerate(events)}
assert all(pos[a]<pos[b] for a,b in constraints)
violations=[v for (a,b),v in edges.items() if pos[b]>=pos[a]]
assert len(violations)==len(residual)
nonblank=sum(sum(bool(l.strip()) for l in s['text'].split('\n')) for s in sources.values())
data={'revision':revision,'palette':palette,'descriptions':{d:domains[d] for d in counts},'layerPalette':layers,'layerDescriptions':{k:k+' responsibility' for k in layers},'manifest':manifest,'sections':sections,'phases':phases,'edges':list(edges.values()),'constraints':list(constraints.values()),'events':events,'previousReplayEvents':events,'legacyReplayEvents':{},'legacyIdMap':{},'replayVersion':1,'audit':{'status':'Interim snapshot after Batch 4; not final Batch 6 audit','tracked':len(files)+len(excluded),'files':len(files),'domains':len(counts),'blocks':len(ids),'steps':len(events),'sourceNonblank':nonblank,'coveredNonblank':nonblank,'edges':len(edges),'hardConstraints':len(constraints),'hardViolations':0,'residual':len(violations),'counts':counts,'fileSwitches':sum(blockpaths[a]!=blockpaths[b] for a,b in zip(order,order[1:])),'excluded':excluded,'unresolved':['Class member dispatch, nested imports, dynamic calls, configuration consumers and full semantic/relationship review deferred to Batch 6.'],'residualEdges':violations}}
out.mkdir(parents=True,exist_ok=True)
for fname,glob,obj in [('source-01.js','TEXTTOSQL_SOURCE_PARTS',sources),('project-data.js','TEXTTOSQL_DATA',data)]:
    (out/fname).write_text('window.'+glob+'='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
rows=''.join(f'<tr><td>{html.escape(d)}</td><td>{v["blocks"]}</td><td>{v["primary"]}</td><td>{v["members"]}</td></tr>' for d,v in counts.items())
audit=data['audit']
(out/'coverage.html').write_text(f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Day 04 interim source coverage</title><style>body{{font:15px system-ui;background:#222429;color:#e0e3e9;max-width:1050px;margin:32px auto;padding:0 16px}}a{{color:#a3d5ef}}table{{border-collapse:collapse;width:100%}}th,td{{padding:8px;border-bottom:1px solid #484b53;text-align:left}}pre{{white-space:pre-wrap;overflow-wrap:anywhere}}code{{overflow-wrap:anywhere}}</style><h1>Text-to-SQL Agent — Batch 4 preview</h1><p>Source snapshot <code>{revision}</code>. Reconstructed learning replay; not actual authoring chronology or runtime trace. The final classification, static-reference audit and deployment acceptance remain planned for Batches 6–7.</p><p>{len(files)} indexed files · {len(ids)} coordinates · {len(events)} replay steps · {len(counts)} domains · {len(edges)} conservative static references.</p><h2>Domain inventory</h2><table><tr><th>Domain</th><th>Coordinates</th><th>Primary files</th><th>Members</th></tr>{rows}</table><h2>Exclusions, constraints and limits</h2><p>Unmodified upstream baseline, generated lock and result artifacts, attribution and descriptive documentation are excluded from this interim enhanced-source map. Baseline wrappers and provenance remain included. Actual source text is embedded and verified.</p><pre>{html.escape(json.dumps(audit,indent=2,ensure_ascii=False))}</pre><p><a href="index.html">Back to simulation</a></p></html>''',encoding='utf-8')
print(json.dumps(audit,indent=2,ensure_ascii=False))
