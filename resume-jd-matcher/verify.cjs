// Offline verifier. Run: node verify.cjs /path/to/pinned/project
// Includes direct execution of pure functions extracted from the actual UI.
// It deliberately does not claim real DOM, clipboard, or browser visual QA.
'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict'),vm=require('node:vm');
const dir=__dirname,root=process.argv[2];
if(!root)throw Error('Pass the pinned enhanced project directory');
const {execFileSync}=require('node:child_process');
const inventory=JSON.parse(fs.readFileSync(path.join(dir,'pinned-inventory.json'),'utf8'));
const dep=JSON.parse(fs.readFileSync(path.join(dir,'dependency-audit.json'),'utf8'));
const assets=JSON.parse(fs.readFileSync(path.join(dir,'assets.json'),'utf8'));
const ctx=vm.createContext({window:{}});
for(const file of assets.scripts.filter(n=>n!=='code-ide.js'))vm.runInContext(fs.readFileSync(path.join(dir,file),'utf8'),ctx,{filename:file});
const d=JSON.parse(JSON.stringify(ctx.window.RESUME_JD_DATA)),s=JSON.parse(JSON.stringify(ctx.window.RESUME_JD_SOURCE_PARTS)),audit=dep.audit;
const blob=b=>crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
assert.equal(inventory.revision,d.revision);assert.equal(dep.revision,d.revision);
assert.equal(assets.revision,d.revision);
const pinned=execFileSync('git',['-C',path.dirname(dir),'ls-tree','-rl','-z',d.revision,'resume-jd-matcher/project/'],{encoding:'utf8'}).split('\0').filter(Boolean).map(row=>{const [meta,full]=row.split('\t'),[mode,type,sha,size]=meta.split(/ +/);return {path:full.replace(/^resume-jd-matcher\/project\//,''),sha,size:Number(size)}});
assert.deepEqual(pinned,inventory.files.map(({path,sha,size})=>({path,sha,size})));
const pinnedHistory=execFileSync('git',['-C',path.dirname(dir),'log','--reverse','--format=%H',d.revision,'--','resume-jd-matcher/'],{encoding:'utf8'}).trim().split('\n');
assert.deepEqual(JSON.parse(fs.readFileSync(path.join(dir,'authored-history.json'),'utf8')).commits.map(c=>c.commit),pinnedHistory);

const pmap=new Map(inventory.files.map(x=>[x.path,x]));assert.equal(pmap.size,inventory.files.length);
for(const f of inventory.files){const actual=fs.readFileSync(path.join(root,f.path));assert.equal(actual.length,f.size,f.path);assert.equal(blob(actual),f.sha,f.path);assert(Object.hasOwn(d.manifest,f.path)!==Object.hasOwn(audit.excluded,f.path),f.path+' must be indexed XOR excluded')}
assert.equal(Object.keys(d.manifest).length+Object.keys(audit.excluded).length,inventory.files.length);
assert.equal(Object.keys(s).length,Object.keys(d.manifest).length);
assert.equal(Object.keys(audit.unreadable).length,0);
const id=(p,b)=>p+'#L'+b.start+'-L'+b.end;
const pos=new Map(d.events.map((e,i)=>[e,i+1])),byId=new Map(),byPath=new Map(),fileSteps=new Map(),counts={},kinds={},layers={};
assert.equal(pos.size,d.events.length);
for(const k of Object.keys(d.palette))counts[k]={blocks:0,primary:0,members:0};
let nonblank=0,linesCount=0,mixed=0;
for(const [p,f] of Object.entries(d.manifest)){
 const bytes=Buffer.from(s[p].text,'utf8');assert(bytes.equals(fs.readFileSync(path.join(root,p))),'embedded bytes '+p);assert.equal(blob(bytes),pmap.get(p).sha);assert.equal(s[p].sha,pmap.get(p).sha);
 assert(Object.hasOwn(d.layerPalette,f.layer)&&f.layerEvidence);layers[f.layer]=(layers[f.layer]||0)+1;
 assert(Object.hasOwn(counts,f.primary));counts[f.primary].primary++;
 const lines=s[p].text.split('\n'),actualLength=lines.length-Number(lines.at(-1)==='');
 const covered=new Set(),members=new Set(),bs=[];let last=0;
 for(const b of f.blocks){
  const bid=id(p,b);assert(!byId.has(bid)&&pos.has(bid),bid);
  assert(b.start===last+1&&b.start<=b.end&&b.end<=actualLength,bid+' range');
  assert(b.comment&&b.commentOrigin&&b.name);assert(Object.values(b.position).every(Number.isFinite));assert(Object.hasOwn(counts,b.domain));
  for(let n=b.start;n<=b.end;n++){assert(!covered.has(n));covered.add(n)}
  last=b.end;members.add(b.domain);counts[b.domain].blocks++;kinds[b.kind]=(kinds[b.kind]||0)+1;
  const block={...b,path:p,id:bid,number:pos.get(bid)};byId.set(bid,block);bs.push(block);
 }
 assert.equal(last,actualLength);assert.equal(covered.size,actualLength);
 assert(members.has(f.primary),'primary must be represented');
 for(const x of members)counts[x].members++;
 if(members.size>1)mixed++;
 for(let i=0;i<actualLength;i++)if(lines[i].trim()){assert(covered.has(i+1));nonblank++}
 linesCount+=actualLength;fileSteps.set(p,pos.get('file:'+p));byPath.set(p,bs);
}
assert.deepEqual(counts,audit.counts);assert.deepEqual(kinds,audit.blockKinds);assert.deepEqual(layers,audit.layers);
assert.equal(mixed,audit.mixedFiles);assert.equal(nonblank,audit.coveredNonblank);assert.equal(nonblank,audit.sourceNonblank);assert.equal(linesCount,audit.sourceLines);
assert.equal(byId.size,audit.blocks);assert.equal(byPath.size,audit.files);assert.equal(d.events.length,byId.size+byPath.size);assert.equal(d.events.length,audit.steps);
assert.equal(Object.values(counts).reduce((a,x)=>a+x.blocks,0),byId.size);assert(Object.values(counts).every(x=>x.blocks>0));
assert.equal(Object.values(counts).reduce((a,x)=>a+x.primary,0),byPath.size);assert.equal(d.sections.flatMap(x=>x[1]).length,Object.keys(counts).length);
assert.equal(new Set(d.sections.flatMap(x=>x[1])).size,Object.keys(counts).length);
assert.deepEqual(d.phases.flatMap(x=>x.ids),d.events.filter(e=>!e.startsWith('file:')));
console.log('PASS pinned tracked blobs:',inventory.files.length,'embedded files:',byPath.size,'exclusions:',Object.keys(audit.excluded).length,'ranges:',byId.size,'nonblank lines:',nonblank,'domains:',Object.keys(counts).length,'mixed files:',mixed);

// The saved grouped ranges contain their actual record identities. Independently
// reconstruct the JSON files from all exact ranges and verify principal counts.
for(const [p,expected] of Object.entries({'fixtures/corpus.json':32,'evals/fixture_manifest.json':32,'evals/gold_v1.json':15,'evals/batch5_scripted_outputs.json':15,'evals/batch5_workload.json':50})){
 const v=JSON.parse(s[p].text);
 const original=Array.isArray(v)?v:v.resumes?[...v.resumes,...v.job_descriptions]:v.files||v.records||v.rows;
 assert.equal(original.length,expected);
 const grouped=d.manifest[p].blocks.flatMap(b=>b.recordIds||[]);
 assert.equal(grouped.length,expected,p);
 assert.deepEqual(grouped,original.map((r,i)=>r.id||r.document_id||r.review_id||r.case||String(i+1)),p+' record identity/order');
}
for(const group of dep.groups){const b=byId.get(group.id);assert(b);assert.deepEqual(b.recordIds,group.records);assert(b.recordIds.length>0&&b.recordIds.length<=5);}
assert.equal(dep.groups.length,audit.recordGroups);
assert.equal(dep.groups.reduce((n,g)=>n+g.records.length,0),audit.groupedRecords);
console.log('PASS',audit.groupedRecords,'record identities preserved within',audit.recordGroups,'grouped coordinates; primary corpus, manifest, gold, saved output and workload order independently checked.');
// Reconcile source direction and hard constraints, including honest exceptions.
const edges=new Set(),viols=[];
for(const e of d.edges){
 assert(byId.has(e.from)&&byId.has(e.to)&&e.from!==e.to&&e.evidence&&e.confidence&&e.extractionMethod);
 const key=e.from+'|'+e.to;assert(!edges.has(key));edges.add(key);
 const [before,after]=e.learningDirection==='source-before-target'?[e.from,e.to]:[e.to,e.from];if(pos.get(before)>=pos.get(after))viols.push(e);
 const from=byId.get(e.from),line=e.evidence.match(/^(.+?):(\d+) (.*)$/);
 assert(line&&line[1]===e.evidencePath&&Number(line[2])===e.evidenceLine);
 const source=s[e.evidencePath].text.split('\n')[e.evidenceLine-1];assert(source!==undefined);
 assert.equal(line[3],source.trim().replace(/\s+/g,' ').slice(0,190),e.evidence);
 assert.equal(from.path,e.evidencePath);assert(e.evidenceLine>=from.start&&e.evidenceLine<=from.end);

}
assert.equal(edges.size,audit.edges);assert.deepEqual(viols,audit.residualEdges);
const constraints=new Set();
for(const c of dep.constraints){
 assert(byId.has(c.before)&&byId.has(c.after));assert(c.reason&&['structural','procedural','pedagogical'].includes(c.category));
 const key=c.before+'|'+c.after;assert(!constraints.has(key));constraints.add(key);assert(pos.get(c.before)<pos.get(c.after),c.reason+' '+key);
}
assert.equal(constraints.size,audit.hardConstraints);assert.equal(audit.hardViolations,0);
const naive=new Map([...byPath].flatMap(([p,bs])=>['file:'+p,...bs.map(b=>b.id)]).map((id,i)=>[id,i+1]));
const priorStatic=d.edges.filter(e=>{const [a,b]=e.learningDirection==='source-before-target'?[e.from,e.to]:[e.to,e.from];return naive.get(a)>=naive.get(b)}).length;
const priorHard=dep.constraints.filter(c=>naive.get(c.before)>=naive.get(c.after)).length;
assert.equal(priorStatic,audit.beforeStaticViolations);assert.equal(priorHard,audit.beforeHardViolations);
console.log('PASS naive source-path order violations re-counted:',priorStatic,'static,',priorHard,'hard');

const blockEvents=d.events.filter(e=>!e.startsWith('file:'));assert.equal(blockEvents.slice(1).filter((e,i)=>byId.get(e).path!==byId.get(blockEvents[i]).path).length,audit.fileSwitches);
console.log('PASS directed pairs:',edges.size,'static violations:',viols.length,'hard constraints:',constraints.size,'hard violations: 0');
// Every build/rewind event independently checked.
const files=new Set(),built=new Set(),replay=[],remaining=new Map([...byPath].map(([p])=>[p,0]));
for(let i=0;i<d.events.length;i++){
 const e=d.events[i];
 if(e.startsWith('file:')){
  const p=e.slice(5);assert(byPath.has(p)&&!files.has(p));assert.equal(fileSteps.get(p),i+1);assert.equal(byId.get(d.events[i+1]).path,p);assert.equal(remaining.get(p),0);
  files.add(p);replay.push({kind:'file',path:p});
 }else{
  const b=byId.get(e);assert(b&&files.has(b.path)&&!built.has(e));built.add(e);remaining.set(b.path,remaining.get(b.path)+1);replay.push({kind:'block',path:b.path,block:b});
 }
 assert.equal(files.size+built.size,i+1);
}
assert.equal(built.size,byId.size);assert.equal(files.size,byPath.size);
for(let i=replay.length-1;i>=0;i--){
 const e=replay[i];if(e.kind==='file'){assert.equal(remaining.get(e.path),0);assert(files.delete(e.path))}
 else{assert(built.delete(e.block.id));remaining.set(e.path,remaining.get(e.path)-1)}
 assert.equal(files.size+built.size,i);
}
console.log('PASS',replay.length,'forward and',replay.length,'reverse transitions; file creations:',byPath.size);
// Read UI source and execute the exact pure function definitions in a VM with
// deterministic text measurement. This is logic/geometry QA, not DOM QA.
const ui=fs.readFileSync(path.join(dir,'code-ide.js'),'utf8');
new vm.Script(ui);const page=fs.readFileSync(path.join(dir,'index.html'),'utf8');
for(const file of assets.scripts)assert(page.includes(file+'?v='+assets.version));
function section(start,end){const a=ui.indexOf(start),b=ui.indexOf(end,a+start.length);assert(a>=0&&b>a,start);return ui.slice(a,b)}
const test=vm.createContext({data:d,sources:Object.fromEntries(Object.entries(s).map(([p,v])=>[p,v.text])),byPath,byId,eventNumbers:pos,replay,blocks:[...byId.values()],paths:[...byPath.keys()],manifest:d.manifest,firstFileStep:fileSteps,groupNames:Object.keys(d.palette),domainTitles:d.domainTitles,overviewSections:d.sections,autoExpandDomain:true,step:0,
 ctx:{font:'',measureText:t=>({width:String(t).length*7})},historyTag:'resume-jd-matcher-code-ide-v'+d.replayVersion+'-'+d.revision.slice(0,12),replayVersion:d.replayVersion,
 domain:p=>d.manifest[p].primary,domainTitle:k=>d.domainTitles[k]||k,base:p=>p.split('/').pop(),esc:text=>String(text).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))});
vm.runInContext(section('function excerpt(b){','const referenceIndex=')+
 section('function acceptedHistoryTag(tag){','function restoreView(s)')+
 section('function editorLineMask(path,at,preview=null){','function updateBuildToggle()')+
 section('function focusVerticalBounds(p,rings,h){','function revealSelectedNode()')+
 section('function wrapMapLabel(text,maxWidth','// All-domains view:')+
 section('function overviewFileLayout(path,items,empty','function drawOverviewRing(')+
 section('const pyKeywords=','let connectionEnabled=')+'\nthis.logic={excerpt,migrateReplaySnapshot,editorLineMask,builtFileText,focusVerticalBounds,autoFocusDelta,overviewLayout,overviewFileLayout,mapLabelLayout,highlight};',test,{filename:'code-ide-pure-functions.js'});
const L=test.logic;
for(const [p,bs] of byPath){
 const creation=fileSteps.get(p);assert.equal(L.builtFileText(p,creation),'');assert.equal(L.builtFileText(p,replay.length),s[p].text);
 assert(!L.editorLineMask(p,creation).some(Boolean));
 for(const b of bs){
  const before=L.editorLineMask(p,b.number-1),after=L.editorLineMask(p,b.number),preview=L.editorLineMask(p,b.number-1,b);
  const lines=s[p].text.split('\n');
  // Copy exact original range text in UI convention (line separators, no
  // synthetic trailing separator); full file copy includes final newline.
  const bytes=fs.readFileSync(path.join(root,p),'utf8').split('\n').slice(b.start-1,b.end).join('\n');assert.equal(L.excerpt(b),bytes,b.id);
  for(let i=b.start-1;i<b.end;i++){
   assert.equal(after[i],1,b.id);assert.equal(preview[i],2,b.id);
   if(lines[i].trim())assert.equal(before[i],0,b.id+' early reveal');
  }
  for(let i=0;i<lines.length;i++)if(i<b.start-1||i>=b.end){if(lines[i].trim())assert.equal(before[i],after[i],b.id+' affected another block')}
 }
}
console.log('PASS actual UI line masks and exact excerpt helper for',byId.size,'blocks; full source and empty creation for',byPath.size,'files');
// All V1 prefixes and mapped IDs are independently verified against actual historical events.
assert.equal(L.migrateReplaySnapshot({tag:'other-project',replayVersion:1,step:9}),null);
for(let i=0;i<=replay.length;i++){
 const saved={tag:test.historyTag,replayVersion:d.replayVersion,step:i,selected:replay[i-1]?.block?.id||null};
 assert.equal(L.migrateReplaySnapshot(saved),saved);
}
const old=d.migration,legacy=JSON.parse(fs.readFileSync(path.join(dir,'migration-audit.json'),'utf8'));
assert.deepEqual(old,legacy);
const v1raw=execFileSync('git',['-C',path.dirname(dir),'show',old.oldIDECommit+':resume-jd-matcher/project-data.js'],{encoding:'utf8'}).split('\n')[0];
const oldData=JSON.parse(v1raw.replace(/^window.RESUME_JD_DATA=/,'').replace(/;$/,''));
assert.deepEqual(old.oldEvents,oldData.events);assert.equal(old.oldRevision,oldData.revision);
assert.equal(Object.keys(old.map).length,old.oldEvents.length);let max=0;const seen=new Set();let maxExtra=0;
for(let i=0;i<=old.oldEvents.length;i++){
 const event=old.oldEvents[i-1];if(event){const target=old.map[event];assert(pos.has(target));max=Math.max(max,pos.get(target));seen.add(target)}
 const selected=event?.startsWith('file:')?null:event||null;
 const migrated=L.migrateReplaySnapshot({tag:old.oldTag,replayVersion:1,step:i,selected,trace:selected,connectionOrigin:selected,connectionReturn:{step:i,selected}});
 assert.equal(migrated.step,max);assert.equal(old.prefix[i],max);assert.equal(migrated.selected,selected?old.map[selected]:null);assert.equal(migrated.connectionReturn.step,max);
 maxExtra=Math.max(maxExtra,max-seen.size);
}
assert.equal(old.maxExtraEvents,maxExtra);
console.log('PASS current snapshots at every prefix; actual V1',old.oldEvents.length+1,'prefixes mapped minimally, max additional events',maxExtra);
// Test stable reserved layout for adjacent same-domain block events and all
// compact block events; allow required temporary creation/expansion transitions.
const layouts=new Map();let stable=0,creationMarkers=0,narrow=0;
function makeLayout(i,w,expand){const e=replay[i-1],creating=e?.kind==='file'?d.manifest[e.path].primary:null;return L.overviewLayout(w,720,[...byId.values()].filter(b=>b.number<=i),i,creating,expand)}
for(const w of [800,380]){
 let previous=null;
 for(let i=1;i<=replay.length;i++){
  const e=replay[i-1],l=makeLayout(i,w,false);assert.equal(l.groups.length,Object.keys(d.palette).length);
  assert(l.sections.every(x=>x.rows.every(row=>row.length<=5)));assert(l.groups.every(g=>g.r===50));
  if(e.kind==='file'){const g=l.groups.find(g=>g.name===d.manifest[e.path].primary);assert(g.visible&&g.creationMarker?.path===e.path&&g.creationMarker.empty);creationMarkers++}
  if(previous&&e.kind==='block'&&replay[i-2]?.kind==='block'){
   for(const g of l.groups){const old=previous.groups.find(x=>x.name===g.name);assert.equal(g.x,old.x);assert.equal(g.y,old.y);}stable++;
  }
  previous=l;if(w===380)narrow++;
 }
}
for(let i=1;i<=replay.length;i++){
 const e=replay[i-1];if(e.kind==='file'){
  const l=makeLayout(i,800,true),g=l.groups.find(g=>g.name===d.manifest[e.path].primary);
  assert(g.expanded&&g.files.some(f=>f.path===e.path&&f.empty));assert.equal(l.groups.filter(x=>x.expanded).length,1);
 }else if(i>1&&replay[i-2].kind==='block'&&replay[i-2].block.domain===e.block.domain){
  const a=makeLayout(i-1,800,true),b=makeLayout(i,800,true),old=a.groups.find(x=>x.name===e.block.domain),now=b.groups.find(x=>x.name===e.block.domain);
  if(old.expanded&&now.expanded){assert.equal(old.r,now.r);assert.equal(old.x,now.x);assert.equal(old.y,now.y);for(const f of old.files){const next=now.files.find(x=>x.path===f.path);assert.equal(f.x,next.x);assert.equal(f.y,next.y);for(const pt of f.points){const q=next.points.find(x=>x.b.id===pt.b.id);assert.equal(pt.x,q.x);assert.equal(pt.y,q.y)}}stable++}
 }
}
console.log('PASS pure geometry with deterministic text measurement:',stable,'stable adjacent layouts,',creationMarkers,'compact creation checks,',narrow,'narrow layout events');
const same=(a,b)=>assert.deepEqual(JSON.parse(JSON.stringify(a)),b);
same(L.autoFocusDelta({x:100,y:100,r:6},800,600,12),{dx:0,dy:0});
assert(L.autoFocusDelta({x:799,y:100,r:6},800,600,12).dx<0);
assert(L.autoFocusDelta({x:-20,y:100,r:6},800,600,12).dx>0);
const v=L.focusVerticalBounds({x:80,y:70,r:4},[{x:80,y:70,r:30,focusTop:2,focusBottom:116}],600);
assert.equal(L.autoFocusDelta({x:80,y:70,r:4},800,600,12,v).dy,12);
const unescape=t=>t.replace(/<\/?span(?: class="[^"]+")?>/g,'').replace(/&(?:amp|lt|gt|quot|#39);/g,k=>({'&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&#39;':"'"}[k]));
for(const [p,value] of Object.entries(s)){
 const colored=L.highlight(value.text,p),lines=value.text.split('\n');assert.equal(colored.length,lines.length);for(let i=0;i<lines.length;i++)assert.equal(unescape(colored[i]),lines[i],p+':'+i);
}
const multiline=L.highlight('x = """hello\nworld"""\ny = 3\n# note','example.py');assert(multiline[1].includes('string'));assert(!multiline[2].includes('string'));assert(multiline[3].includes('comment'));
console.log('PASS syntax lexer text preservation for all indexed files and Python multiline string ending');
console.log('PASS offline verification:',audit.blocks,'coordinates;',audit.steps,'events;',Object.keys(audit.counts).length,'domains; V1 migration verified. Real browser QA is separate.');
