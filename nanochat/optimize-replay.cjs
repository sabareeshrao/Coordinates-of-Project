// Reproducible history-informed source and artifact dependency review.
module.exports = function optimize(data,sources,priorV1,priorV2) {
 const ids=[],byId=new Map(),byPath=new Map(),sourceLines={};
 for(const [p,f] of Object.entries(data.manifest)){sourceLines[p]=sources[p].text.split("\n");const bs=f.blocks.map(b=>({...b,path:p,id:`${p}#L${b.start}-L${b.end}`}));byPath.set(p,bs);for(const b of bs){ids.push(b.id);byId.set(b.id,b)}}
 const blockAt=(p,line)=>{const b=byPath.get(p)?.find(b=>b.start<=line&&b.end>=line);if(!b)throw Error(`No block at ${p}:${line}`);return b};
 const symbol=(p,name)=>{const bs=byPath.get(p)?.filter(b=>b.name===name);if(bs?.length!==1)throw Error(`Ambiguous symbol ${p}:${name}`);return bs[0]};
 const oldOrder=new Map(priorV2.map((id,i)=>[id,i+1]));
 const edgeKey=(a,b)=>a+"|"+b;const es=new Map(data.edges.map(e=>[edgeKey(e.from,e.to),e])),cs=new Map(data.constraints.map(c=>[edgeKey(c.before,c.after),c]));
 let removedShellEdges=0,addedStatic=0,addedPrereqs=0;const reviewed=[];
 function edge(a,b,evidence,kind="reviewed static reference"){
  if(a.id===b.id)return;const k=edgeKey(a.id,b.id);if(!es.has(k)){es.set(k,{from:a.id,to:b.id,evidence,kind});addedStatic++} }
 function req(a,b,reason){if(a.id===b.id)return;const k=edgeKey(a.id,b.id);if(!cs.has(k)){cs.set(k,{before:a.id,after:b.id,reason});addedPrereqs++}}
 function at(p,line,pattern){const l=sourceLines[p]?.[line-1];if(l===undefined||!pattern.test(l))throw Error(`Evidence mismatch ${p}:${line} ${pattern} ${l}`);return blockAt(p,line)}
 // Source-supported typed method calls. Keep precise evidence and resolve only named receivers
 // with established types in the listed files. Unknown/dynamic dispatch is not guessed.
 const G="nanochat/gpt.py",E="nanochat/engine.py",T="nanochat/tokenizer.py",C="nanochat/checkpoint_manager.py",O="nanochat/optim.py",BT="scripts/base_train.py",BE="scripts/base_eval.py",SFT="scripts/chat_sft.py",RL="scripts/chat_rl.py",CE="scripts/chat_eval.py",CLI="scripts/chat_cli.py",IB="scripts/infer_bench.py",TT="scripts/tok_train.py",TE="scripts/tok_eval.py",D="nanochat/dataloader.py",DS="nanochat/dataset.py";
 const explicit=[
 [G,113,/kv_cache\.get_layer_cache\(/,E,"KVCache.get_layer_cache"],
 [G,123,/kv_cache\.advance\(/,E,"KVCache.advance"],
 [G,467,/kv_cache\.get_pos\(/,E,"KVCache.get_pos"],
 [G,147,/CausalSelfAttention\(/,G,"CausalSelfAttention.__init__"],
 [G,148,/MLP\(/,G,"MLP.__init__"],
 [G,151,/self\.attn\(/,G,"CausalSelfAttention.forward"],
 [G,152,/self\.mlp\(/,G,"MLP.forward"],
 [E,131,/other\.get_pos\(/,E,"KVCache.get_pos"],
 [E,217,/kv_cache_decode\.prefill\(/,E,"KVCache.prefill"],
 [BT,151,/model\.init_weights\(/,G,"GPT.init_weights"],
 [BT,257,/model\.estimate_flops\(/,G,"GPT.estimate_flops"],
 [BT,308,/model\.setup_optimizer\(/,G,"GPT.setup_optimizer"],
 [BT,472,/engine\.generate_batch\(/,E,"Engine.generate_batch"],
 [BT,123,/tokenizer\.get_vocab_size\(/,T,"RustBPETokenizer.get_vocab_size"],
 [BE,184,/engine\.generate_batch\(/,E,"Engine.generate_batch"],
 [BE,192,/engine\.generate_batch\(/,E,"Engine.generate_batch"],
 [SFT,120,/model\.estimate_flops\(/,G,"GPT.estimate_flops"],
 [SFT,132,/model\.setup_optimizer\(/,G,"GPT.setup_optimizer"],
 [SFT,195,/tokenizer\.get_bos_token_id\(/,T,"RustBPETokenizer.get_bos_token_id"],
 [SFT,208,/tokenizer\.render_conversation\(/,T,"RustBPETokenizer.render_conversation"],
 [SFT,405,/tokenizer\.get_vocab_size\(/,T,"RustBPETokenizer.get_vocab_size"],
 [RL,96,/tokenizer\.render_for_completion\(/,T,"RustBPETokenizer.render_for_completion"],
 [RL,106,/engine\.generate_batch\(/,E,"Engine.generate_batch"],
 [RL,166,/tokenizer\.render_for_completion\(/,T,"RustBPETokenizer.render_for_completion"],
 [RL,170,/engine\.generate_batch\(/,E,"Engine.generate_batch"],
 [RL,197,/model\.setup_optimizer\(/,G,"GPT.setup_optimizer"],
 [CE,41,/tokenizer\.render_for_completion\(/,T,"RustBPETokenizer.render_for_completion"],
 [CE,43,/engine\.generate_batch\(/,E,"Engine.generate_batch"],
 [CE,91,/tokenizer\.get_bos_token_id\(/,T,"RustBPETokenizer.get_bos_token_id"],
 [CE,106,/tokenizer\.render_for_completion\(/,T,"RustBPETokenizer.render_for_completion"],
 [CLI,30,/tokenizer\.get_bos_token_id\(/,T,"RustBPETokenizer.get_bos_token_id"],
 [IB,132,/model\.kv_bytes_per_token\(/,G,"GPT.kv_bytes_per_token"],
 [IB,134,/model\.kv_read_bytes\(/,G,"GPT.kv_read_bytes"],
 [IB,173,/model\.estimate_decode_flops\(/,G,"GPT.estimate_decode_flops"],
 [IB,188,/model\.estimate_prefill_flops\(/,G,"GPT.estimate_prefill_flops"],
 [IB,221,/model\.estimate_decode_flops\(/,G,"GPT.estimate_decode_flops"],
 [C,103,/model\.init_weights\(/,G,"GPT.init_weights"],
 [C,113,/tokenizer\.get_vocab_size\(/,T,"RustBPETokenizer.get_vocab_size"],
 [TT,58,/tokenizer\.save\(/,T,"RustBPETokenizer.save"],
 [TT,83,/tokenizer\.decode_single_token_bytes\(/,T,"RustBPETokenizer.decode_single_token_bytes"],
 [E,192,/self\.tokenizer\.get_bos_token_id\(/,T,"RustBPETokenizer.get_bos_token_id"],
 [E,284,/self\.tokenizer\.get_bos_token_id\(/,T,"RustBPETokenizer.get_bos_token_id"],
 [E,313,/tokenizer\.get_bos_token_id\(/,T,"RustBPETokenizer.get_bos_token_id"],
 ];
 // Some exact calls shift within the cited source range in upstream; resolve nearest unique
 // source line within a bounded four-line window, rather than fabricate a line number.
 for(const [p,line,pattern,toPath,name] of explicit){let actual=line;if(!pattern.test(sourceLines[p]?.[actual-1]||"")){const matches=[];for(let i=Math.max(1,line-4);i<=Math.min(sourceLines[p].length,line+4);i++)if(pattern.test(sourceLines[p][i-1]))matches.push(i);if(matches.length!==1)throw Error(`Cannot uniquely resolve ${p}:${line} ${pattern} matches=${matches}`);actual=matches[0]}const a=at(p,actual,pattern),b=symbol(toPath,name);edge(a,b,`${p}:${actual}: ${sourceLines[p][actual-1].trim()} → ${toPath}:${b.start}-${b.end} (${name})`);reviewed.push({from:a.id,to:b.id,line:actual})}
 // Constructor and forward relationships resolved from exact class names and explicit receivers.
 // Restrict scans to known implementations and call sites, skip comments and multiline strings.
 function executableLines(p){let triple=null;return sourceLines[p].map((line,i)=>{let out="",q=null;for(let j=0;j<line.length;){if(triple){const k=line.indexOf(triple,j);if(k<0)break;j=k+3;triple=null;continue}const c=line[j];if(c==="#")break;if(c==="'"||c==='"'){if(line.slice(j,j+3)===c.repeat(3)){triple=c.repeat(3);j+=3;continue}q=c;j++;while(j<line.length){if(line[j]==="\\"){j+=2;continue}if(line[j++]===q)break}out+=" ";continue}out+=c;j++}return {line:i+1,code:out}})}
 const maps={
  [G]:{"Block": [G,"Block.__init__"],"Linear":[G,"Linear.forward"]},
  [E]:{"KVCache":[E,"KVCache.__init__"],"RowState":[E,"RowState.__init__"],"Engine":[E,"Engine.__init__"]},
  [BT]:{"GPT":[G,"GPT.__init__"],"Engine":[E,"Engine.__init__"]},
  [BE]:{"Engine":[E,"Engine.__init__"]},
  [SFT]:{"Engine":[E,"Engine.__init__"]},
  [RL]:{"Engine":[E,"Engine.__init__"]},
  [CE]:{"Engine":[E,"Engine.__init__"]},
  [CLI]:{"Engine":[E,"Engine.__init__"]},
  [IB]:{"Engine":[E,"Engine.__init__"]},
  [C]:{"GPT":[G,"GPT.__init__"]},
 };
 delete maps[G].Linear; // nn.Linear inherits construction; do not claim forward is its constructor.
 for(const [p,m] of Object.entries(maps))for(const {line,code} of executableLines(p))for(const [name,[toPath,target]] of Object.entries(m))if(new RegExp(`(^|[^\\w.])${name}\\s*\\(`).test(code)&&!new RegExp(`\\bclass\\s+${name}\\b`).test(code)){const a=blockAt(p,line),b=symbol(toPath,target);edge(a,b,`${p}:${line} constructs ${name}; ${toPath}:${b.start}-${b.end} defines ${target}`)}
 for(const {line,code} of executableLines(E)){if(/\bself\.model\s*\(/.test(code))edge(blockAt(E,line),symbol(G,"GPT.forward"),`${E}:${line} invokes the supplied GPT model via self.model(); ${G} defines GPT.forward (model interface in nanochat)`)}
 // Explicit nested imports in base_train: earlier scanner only resolved top-level import groups.
 const nested=at(BT,173,/from nanochat\.fp8 import Float8LinearConfig, convert_to_float8_training/);
 for(const name of ["Float8LinearConfig","convert_to_float8_training"])edge(nested,symbol("nanochat/fp8.py",name),`${BT}:173 imports nanochat.fp8.${name} in the optional FP8 branch`);
 // Artifact ordering: these are pedagogical/procedural prerequisites, NOT runtime call edges.
 const tokSave=at(TT,58,/tokenizer\.save\(/),bytesSave=at(TT,90,/torch\.save\(token_bytes/);
 const baseSave=at(BT,478,/save_checkpoint\(/),sftSave=at(SFT,395,/save_checkpoint\(/),rlSave=at(RL,314,/save_checkpoint\(/);
 const datasetEntry=byPath.get(DS).at(-1),tokIterator=symbol(TT,"text_iterator");
 req(datasetEntry,tokIterator,`${DS}:${datasetEntry.start}-${datasetEntry.end} downloads parquet shards; ${TT}:${tokIterator.start}-${tokIterator.end} reads documents to train the tokenizer (artifact availability in workflow).`);
 for(const p of [BT,BE,SFT,TE])for(const {line,code} of executableLines(p)){
  if(/\bget_tokenizer\s*\(/.test(code)&&!/\bdef\s+get_tokenizer\b/.test(code))req(tokSave,blockAt(p,line),`${TT}:58 saves tokenizer.pkl; ${p}:${line} loads tokenizer (artifact prerequisite).`);
  if(/\bget_token_bytes\s*\(/.test(code))req(bytesSave,blockAt(p,line),`${TT}:90 writes token_bytes.pt; ${p}:${line} reads token-byte counts (artifact prerequisite).`);
 }
 req(baseSave,at(BE,150,/load_model\("base"/),`${BT}:478 produces base checkpoint; ${BE}:150 loads base checkpoint for standalone evaluation.`);
 req(baseSave,at(SFT,94,/load_model\("base"/),`${BT}:478 produces base checkpoint; ${SFT}:94 loads base for SFT.`);
 req(baseSave,at(SFT,140,/load_optimizer_state\("base"/),`${BT}:478 saves optimizer state; ${SFT}:140 optionally restores it.`);
 req(baseSave,at(E,312,/load_model\("base"/),`${BT}:478 produces base checkpoint; ${E}:312 standalone engine demo loads base. Library methods remain available before training.`);
 req(sftSave,at(RL,74,/load_model\("sft"/),`${SFT}:395 produces chatsft_checkpoints; ${RL}:74 loads SFT checkpoint for RL.`);
 req(sftSave,at(CLI,27,/load_model\(args\.source/),`${SFT}:395 produces SFT checkpoint; ${CLI}:14 defaults to sft and line 27 loads selected checkpoint.`);
 req(sftSave,at(CE,198,/load_model\(args\.source/),`${SFT}:395 produces SFT checkpoint; ${CE}:198 loads a selected chat checkpoint. Speedrun evaluates SFT first.`);
 req(baseSave,at(IB,113,/load_model\(args\.source/),`${BT}:478 produces base checkpoint; ${IB}:113 loads chosen checkpoint for inference benchmark.`);
 req(symbol(BE,"evaluate_core"),at(BT,445,/evaluate_core\(/),`${BE}:57 defines reusable CORE evaluation; ${BT}:445 calls it during pretraining; standalone evaluator main follows base training.`);
 // Configuration fields and constructor dependencies clarify model structure without inventing call edges.
 const cfg=symbol(G,"GPTConfig.sequence_len");
 for(const name of ["CausalSelfAttention.__init__","MLP.__init__","GPT.__init__","GPT._compute_window_sizes"])req(cfg,symbol(G,name),`${G}:${cfg.start}-${cfg.end} defines GPTConfig dimensions; ${name} reads config values.`);
 req(symbol(G,"GPT.__init__"),symbol(G,"GPT.init_weights"),`${G}:157-201 creates model state; 203-268 initializes actual tensor weights.`);
 req(symbol(G,"GPT.init_weights"),symbol(G,"GPT.forward"),`${G}:203-268 initializes weights/rotary buffers before forward at 459-524 (learning prerequisite).`);
 req(symbol(T,"RustBPETokenizer.render_conversation"),symbol(SFT,"sft_data_generator_bos_bestfit"),`${T}:140-224 provides assistant-only training masks; ${SFT}:208 consumes ids and masks (March 3 completion-only masking).`);
 // Replace coarse shell edges (last statement and commented examples) with real executable entrypoints.
 for(const [key,e] of [...es])if(e.from.startsWith("runs/")&&/ invokes -m /.test(e.evidence)){es.delete(key);removedShellEdges++}
 const entry={
  "nanochat.dataset":[DS,datasetEntry],
  "scripts.tok_train":[TT,bytesSave],
  "scripts.tok_eval":[TE,byPath.get(TE).find(b=>b.start<=203&&b.end>=203)||byPath.get(TE).at(-1)],
  "scripts.base_train":[BT,baseSave],
  "scripts.base_eval":[BE,symbol(BE,"main")],
  "scripts.chat_sft":[SFT,sftSave],
  "scripts.chat_rl":[RL,rlSave],
  "scripts.chat_eval":[CE,at(CE,198,/load_model/)],
  "scripts.chat_cli":[CLI,at(CLI,45,/while/)],
  "scripts.infer_bench":[IB,symbol(IB,"main")]
 };
 for(const p of byPath.keys())if(p.startsWith("runs/"))for(let i=0;i<sourceLines[p].length;i++){const line=sourceLines[p][i];if(/^\s*#/.test(line))continue;for(const m of line.matchAll(/(?:^|\s)-m\s+((?:nanochat|scripts)\.[\w.]+)/g)){const target=entry[m[1]];if(!target)continue;const a=blockAt(p,i+1);edge(a,target[1],`${p}:${i+1} invokes -m ${m[1]}; entrypoint or main execution block ${target[1].id}`,"script invocation");for(const b of byPath.get(target[0]))req(b,a,`${p}:${i+1} invokes module ${m[1]}; teach complete invoked module before shell orchestration.`)}}
 // Choose clear milestone-inspired priority by actual responsibility. Preserve all existing
 // static and structural constraints, while distinguishing standalone demos from reusable code.
 const labels=["01 · Repository and compute foundations","02 · Data acquisition and tokenizer","03 · Tokenizer training and evaluation","04 · Distributed document packing","05 · Attention, precision and optimizer kernels","06 · Transformer model and model cost helpers","07 · Checkpointing, loss and inference library","08 · Task datasets and reusable evaluation","09 · Base model pretraining","10 · Standalone base evaluation","11 · Supervised fine-tuning and chat evaluation","12 · Reinforcement learning","13 · Chat inference and performance benchmark","14 · Verification","15 · Experiment workflows","16 · Research and scaling analysis"];
 const phase=b=>{const p=b.path;if(p===".gitignore"||p===".python-version"||p==="pyproject.toml"||p==="nanochat/common.py")return 0;if(p===DS||p===T)return 1;if(p===TT||p===TE)return 2;if(p===D)return 3;if([O,"nanochat/flash_attention.py","nanochat/fp8.py"].includes(p))return 4;if(p===G)return 5;if([C,"nanochat/loss_eval.py","nanochat/execution.py",E].includes(p))return p===E&&b.start>=302?12:6;if(p.startsWith("tasks/")||p==="nanochat/core_eval.py"||p===BE&&b.start<125)return 7;if(p===BT)return 8;if(p===BE)return 9;if(p===SFT||p===CE)return 10;if(p===RL)return 11;if(p===CLI||p===IB)return 12;if(p.startsWith("tests/"))return 13;if(p.startsWith("runs/"))return 14;return 15};
 const hard=[...cs.values()],edges=[...es.values()];const hardReq=new Map(ids.map(x=>[x,new Set()])),softReq=new Map(ids.map(x=>[x,new Set()]));for(const c of hard){if(!byId.has(c.before)||!byId.has(c.after))throw Error("Invalid constraint");hardReq.get(c.after).add(c.before)}for(const e of edges){if(!byId.has(e.from)||!byId.has(e.to))throw Error("Invalid reference");softReq.get(e.from).add(e.to)}
 const visited=new Set(),order=[];while(order.length<ids.length){
  const avail=ids.filter(id=>!visited.has(id)&&[...hardReq.get(id)].every(x=>visited.has(x)));if(!avail.length)throw Error(`Structural cycle ${ids.filter(x=>!visited.has(x)).slice(0,5)}`);
  const ready=avail.filter(id=>[...softReq.get(id)].every(x=>visited.has(x)));const pool=ready.length?ready:avail;pool.sort((a,b)=>phase(byId.get(a))-phase(byId.get(b))||(oldOrder.get(a)??0)-(oldOrder.get(b)??0));const next=pool[0];visited.add(next);order.push(next)
 }
 const pos=new Map(order.map((x,i)=>[x,i]));const oldHard=hard.filter(c=>oldOrder.get(c.before)>=oldOrder.get(c.after)),oldEdges=edges.filter(e=>oldOrder.get(e.to)>=oldOrder.get(e.from));const hardViol=hard.filter(c=>pos.get(c.before)>=pos.get(c.after)),residual=edges.filter(e=>pos.get(e.to)>=pos.get(e.from));if(hardViol.length)throw Error("Hard violation");
 const phases=[];for(const id of order){const name=labels[phase(byId.get(id))];if(phases.at(-1)?.name!==name)phases.push({name,ids:[]});phases.at(-1).ids.push(id)}
 const events=[],files=new Set();for(const id of order){const p=byId.get(id).path;if(!files.has(p)){files.add(p);events.push("file:"+p)}events.push(id)}
 // Validate all forward and reverse transitions and exact per-file creation adjacency.
 const live=new Set(),opened=new Set();for(let i=0;i<events.length;i++){const e=events[i];if(e.startsWith("file:")){const p=e.slice(5);if(opened.has(p)||byId.get(events[i+1])?.path!==p)throw Error("Bad creation "+p);opened.add(p)}else{const p=byId.get(e)?.path;if(!p||!opened.has(p)||live.has(e))throw Error("Bad forward");live.add(e)}}if(live.size!==ids.length||opened.size!==byPath.size)throw Error("Final counts");for(const e of [...events].reverse())if(e.startsWith("file:")){const p=e.slice(5);if([...live].some(x=>byId.get(x).path===p)||!opened.delete(p))throw Error("Bad reverse file")}else if(!live.delete(e))throw Error("Bad reverse block");if(live.size||opened.size)throw Error("Bad rewind");
 const ep=new Map(events.map((x,i)=>[x,i+1]));const migrate=old=>{let max=0,extra=0;const prev=new Set();for(let i=0;i<old.length;i++){const id=old[i];if(!ep.has(id))throw Error("Migration lost ID");prev.add(id);max=Math.max(max,ep.get(id));if(max<i+1||ep.get(id)>max)throw Error("Bad prefix");extra=Math.max(extra,max-i-1)}if(prev.size!==events.length)throw Error("Legacy count mismatch");return {prefixes:old.length+1,maxAdditionalEvents:extra}};
 const migration={v1:migrate(priorV1),v2:migrate(priorV2)};
 const fileSwitches=order.filter((id,i)=>i>0&&byId.get(id).path!==byId.get(order[i-1]).path).length;
 const originalOrder=data.events;const origPosition=new Map(originalOrder.map((x,i)=>[x,i]));
 const changes={previousEdges:data.edges.length,previousConstraints:data.constraints.length,addedStatic,removedShellEdges,addedPrereqs,edges:edges.length,constraints:hard.length,oldHardViolations:oldHard.length,oldMappedViolations:oldEdges.length,hardViolations:hardViol.length,residual:residual.length,previousFileSwitches:data.audit.fileSwitches,fileSwitches,migration,oldViolatingConstraints:oldHard,oldViolatingReferences:oldEdges,residualReferences:residual,reviewedCallSites:reviewed.length};
 const out={...data,phases,events,edges,constraints:hard,replayVersion:3,previousReplayEvents:priorV1,legacyReplayEvents:{1:priorV1,2:priorV2},audit:{...data.audit,hardConstraints:hard.length,hardViolations:hardViol.length,edges:edges.length,residual:residual.length,fileSwitches,historyCommits:441,historyReviewedChangeSets:11,historyAudit:"history-audit.md",replayOptimization:changes}};
 return {data:out,changes};
};
