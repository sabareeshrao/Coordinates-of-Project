// Independent inventory reconciliation of completed projects; no guessed target counts.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),assert=require('node:assert/strict');
const root=path.dirname(__dirname);
const read=f=>fs.readFileSync(path.join(root,f),'utf8');
const ctx=files=>{const c=vm.createContext({window:{}});for(const f of files)vm.runInContext(read(f),c,{filename:f});return c.window};
const rows=[];
const register=(id,domains,blocks,files,steps)=>{assert.equal(steps,blocks+files);rows.push({id,domains,blocks,files,steps})};
for(const id of ['deep-research-agent','document-qa','self-correcting-rag','text-to-sql-agent','resume-jd-matcher','self-critiquing-writer','gradstudio','nanochat']){
  const w=ctx([id+'/project-data.js',...fs.readdirSync(path.join(root,id)).filter(f=>/^manifest-.*\.js$/.test(f)).sort().map(f=>id+'/'+f)]);
  const d=Object.values(w).find(v=>v?.manifest&&v?.palette), entries=Object.entries(d.manifest);
  const blocks=entries.flatMap(([p,f])=>f.blocks.map(b=>p+'#L'+b.start+'-L'+b.end));
  assert.equal(new Set(blocks).size,blocks.length,id);assert.equal(new Set(d.events).size,d.events.length,id);
  register(id,Object.keys(d.palette).length,blocks.length,entries.length,d.events.length);
}
const p=ctx(['petclinic-domains.js','petclinic-replay-plan.js']);
const pd=p.PETCLINIC_DOMAINS,pp=p.PETCLINIC_REPLAY_PLAN;
assert.equal(Object.keys(pd.blockDomains).length,pp.ids.length);
register('spring-petclinic',Object.keys(pd.domains).length,pp.ids.length,Object.keys(pd.primaryFiles).length,pp.ids.length+Object.keys(pd.primaryFiles).length);
const n=ctx(fs.readdirSync(path.join(root,'nanogpt')).filter(f=>/^source-.*\.js$/.test(f)||f==='replay-plan.js').sort().map(f=>'nanogpt/'+f));
const nf=Object.values(n.NANO_MANIFEST),nb=nf.flatMap(f=>f.blocks),np=n.NANO_REPLAY_PLAN.phases.flatMap(p=>p.ids);
assert.equal(nb.length,np.length);assert.equal(new Set(np).size,np.length);
register('nanogpt',new Set(nb.map(b=>b.domain)).size,nb.length,nf.length,nb.length+nf.length);
const total=a=>Object.fromEntries([['projects',a.length],...['domains','blocks','files','steps'].map(k=>[k,a.reduce((s,x)=>s+x[k],0)])]);
const ai=total(rows.slice(0,6)),standalone=total(rows.slice(6)),all=total(rows);
const markdown=read('catalog.md'),numbers=x=>['domains','blocks','files','steps'].map(k=>x[k].toLocaleString('en-US')).join(' | ');
const catalogRows=markdown.split('\n').filter(l=>l.startsWith('|'));
for (const row of rows){
 const endings=catalogRows.filter(l=>l.endsWith('| '+numbers(row)+' |'));
 assert(endings.length>=1,'Missing inventory row '+row.id);
 if(row.id!=='spring-petclinic')assert(endings.some(l=>l.includes('/'+row.id+'/')),row.id+' link mismatch');
}
assert(markdown.includes('AI Agents Projects — '+ai.projects+' / 20'));
assert(markdown.includes('| **Subtotal** | **'+ai.projects+' / 20** | | '+['domains','blocks','files','steps'].map(k=>'**'+ai[k].toLocaleString('en-US')+'**').join(' | ')+' |'));
assert(markdown.includes('| **Subtotal** | **'+standalone.projects+' projects** | | '+['domains','blocks','files','steps'].map(k=>'**'+standalone[k].toLocaleString('en-US')+'**').join(' | ')+' |'));
assert(markdown.includes('| '+all.projects+' | '+numbers(all)+' |'));
console.log(JSON.stringify({status:'passed',inventory:rows,ai,standalone,collection:all},null,2));
