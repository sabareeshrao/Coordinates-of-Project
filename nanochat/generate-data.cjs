// Regenerate using: node generate-data.cjs (from this directory)
const fs=require('fs'); const path=require('path');
const build=function build(sources,upstream,rev){
 const desc={
 "Project setup":"Sets up the Python environment, project dependencies and repository rules.",
 "Compute setup":"Chooses devices and numeric precision and initializes the compute environment.",
 "Distributed computing":"Coordinates multiple processes and distributed execution.",
 "Logging & metrics":"Reports progress, logs messages and tracks hardware capabilities.",
 "Dataset acquisition":"Finds, downloads and reads training documents.",
 "Data packing":"Batches, tokenizes and packs documents for distributed training.",
 "BPE tokenizer":"Trains, stores and applies the byte-pair tokenizer.",
 "Conversation formatting":"Turns chat messages into token sequences and loss masks.",
 "Tokenizer evaluation":"Measures tokenizer behavior and compression.",
 "Model configuration":"Defines the model's size and structural settings.",
 "Attention & embeddings":"Builds attention, rotary positions and attention windows.",
 "Feed-forward layers":"Applies the feed-forward transformation within each transformer block.",
 "Transformer model":"Assembles, initializes and executes the GPT model.",
 "Flash Attention":"Chooses optimized or fallback attention implementations.",
 "FP8 computation":"Converts and multiplies tensors using reduced precision.",
 "AdamW optimization":"Updates parameters with AdamW.",
 "Muon optimization":"Updates matrix parameters with the Muon optimizer.",
 "Distributed optimizer":"Coordinates optimizer updates and communication across devices.",
 "Training schedules":"Controls learning rates, momentum and weight decay.",
 "Base training":"Trains the base language model and manages its training loop.",
 "Checkpoints":"Saves, restores and locates model and optimizer state.",
 "Supervised fine-tuning":"Trains the model on formatted conversations and instruction tasks.",
 "Reinforcement learning":"Samples responses, scores them and updates the model using rewards.",
 "KV cache":"Stores and reuses attention keys and values during generation.",
 "Token sampling":"Chooses the next token from model scores.",
 "Generation engine":"Runs autoregressive generation and manages per-sequence state.",
 "Calculator tools":"Evaluates calculator expressions during generation.",
 "Command-line chat":"Runs interactive conversations in a terminal.",
 "Loss evaluation":"Measures language-model loss and bits per byte.",
 "Task datasets":"Loads benchmark and conversation tasks and defines their examples.",
 "Task contracts":"Defines common task interfaces and combines task datasets.",
 "Benchmark prompts":"Formats evaluation prompts and batches candidate token sequences.",
 "Benchmark evaluation":"Scores model predictions across evaluation examples and tasks.",
 "Chat evaluation":"Evaluates chat answers using generative and categorical tasks.",
 "Inference performance":"Measures model costs, throughput and inference performance.",
 "Training workflows":"Runs coordinated shell commands for training, evaluation and experiments.",
 "Scaling experiments":"Analyzes how performance and compute change with model scale.",
 "Reference data preparation":"Prepares reference datasets for development and comparison.",
 "Code execution":"Runs generated code for benchmark verification.",
 "Compute estimation":"Estimates compute requirements for model evaluations."
 };
 const sections=[
 ["01 · Project foundations",["Project setup","Compute setup","Distributed computing","Logging & metrics"]],
 ["02 · Data & tokenization",["Dataset acquisition","Data packing","BPE tokenizer","Conversation formatting","Tokenizer evaluation"]],
 ["03 · Transformer architecture",["Model configuration","Attention & embeddings","Feed-forward layers","Transformer model"]],
 ["04 · Accelerated computing",["Flash Attention","FP8 computation","AdamW optimization","Muon optimization","Distributed optimizer"]],
 ["05 · Model training",["Training schedules","Base training","Checkpoints","Supervised fine-tuning","Reinforcement learning"]],
 ["06 · Inference & tools",["KV cache","Token sampling","Generation engine","Calculator tools","Command-line chat","Code execution"]],
 ["07 · Model evaluation",["Loss evaluation","Task datasets","Task contracts","Benchmark prompts","Benchmark evaluation","Chat evaluation","Inference performance"]],
 ["08 · Experimentation",["Training workflows","Scaling experiments","Reference data preparation","Compute estimation"]]];
 const colors=["#65c9a8","#8aa9ef","#f0a275","#cf9ce4","#a9d76e","#e7c86b","#74cfe4","#f28b9d","#9aadec","#b9a0f6","#e2b180","#79d4bd","#fb9db1","#a7cbeb","#f2b56d","#8dd2a2","#d0a5d7","#74c3d4","#c7d58a","#eb9b7a","#9cb9fa","#f0c88b","#89d0bb","#b7a4ea","#ec9bbf","#86c5ec","#d8bf79","#97d7a1","#cc9ee4","#f7ae9d","#72c4b0","#b6c6ee","#e1a6b9","#add182","#e6b48a","#8bd2d9","#b4a5d9","#f19d8a","#d0cd7a","#95b7d9"];
 const layers={"Repository settings":"#b9a5d6","Configuration":"#e6bd72","Model implementation":"#75c2a5","Runtime library":"#65c4de","Data module":"#a9d76e","CLI / training script":"#82a9f4","Benchmark task":"#e6a77c","Testing":"#f48787","Shell workflow":"#b9a0f6","Research notebook":"#d9b2e5","Development tool":"#75b9ed"};
 const layerDescriptions=Object.fromEntries(Object.keys(layers).map(k=>[k,({"Repository settings":"Version control and environment settings","Configuration":"Package metadata and dependencies","Model implementation":"Model math and hardware-accelerated computation","Runtime library":"Reusable runtime and training utilities","Data module":"Dataset and tokenizer implementation","CLI / training script":"Executable training, evaluation or inference entrypoint","Benchmark task":"Evaluation or instruction dataset adapters","Testing":"Automated tests for project behavior","Shell workflow":"Command-line experiment orchestration","Research notebook":"Tracked development analysis notebook; ranges use raw JSON lines","Development tool":"Development data preparation and utilities"})[k]]));
 const defs={"checkpoint_manager":"Checkpoints","common":"Compute setup","core_eval":"Benchmark evaluation","dataloader":"Data packing","dataset":"Dataset acquisition","engine":"Generation engine","execution":"Code execution","flash_attention":"Flash Attention","fp8":"FP8 computation","gpt":"Transformer model","loss_eval":"Loss evaluation","optim":"Distributed optimizer","tokenizer":"BPE tokenizer","base_eval":"Benchmark evaluation","base_train":"Base training","chat_cli":"Command-line chat","chat_eval":"Chat evaluation","chat_rl":"Reinforcement learning","chat_sft":"Supervised fine-tuning","infer_bench":"Inference performance","tok_eval":"Tokenizer evaluation","tok_train":"BPE tokenizer","test_attention_fallback":"Flash Attention","test_engine":"Generation engine","test_execution":"Code execution","test_optim":"Distributed optimizer","test_tasks":"Task contracts","test_tokenizer":"BPE tokenizer","repackage_data_reference":"Reference data preparation","estimate_gpt3_core":"Compute estimation","scaling_analysis":"Scaling experiments"};
 const stem=p=>p.split("/").pop().replace(/\.[^.]+$/,"");
 const primary=p=>p.startsWith("tasks/")?(stem(p)==="common"?"Task contracts":"Task datasets"):p.startsWith("runs/")?"Training workflows":defs[stem(p)]||"Project setup";
 function layer(p){if(p.startsWith("tests/"))return "Testing";if(p.startsWith("tasks/"))return "Benchmark task";if(p.startsWith("runs/"))return "Shell workflow";if(p.startsWith("scripts/"))return "CLI / training script";if(p.endsWith(".ipynb"))return "Research notebook";if(p.startsWith("dev/"))return "Development tool";if(p.endsWith(".toml"))return "Configuration";if(p.startsWith("."))return "Repository settings";if(["gpt","fp8","flash_attention","optim"].includes(stem(p)))return "Model implementation";if(["dataset","dataloader","tokenizer"].includes(stem(p)))return "Data module";return "Runtime library"}
 function classify(p,sym,owner,code,kind){
  let d=primary(p),s=(sym||"").toLowerCase(),o=(owner||"").toLowerCase(),t=code.toLowerCase(),f=stem(p);
  if(kind==="import"||kind==="package")return d;
  if(f==="common"){
   if(/log|print|wandb|peak_|banner/.test(s+" "+o))return "Logging & metrics";
   if(/ddp|dist_info|cleanup/.test(s))return "Distributed computing";
   if(/download|get_base_dir/.test(s))return "Dataset acquisition";
  }
  if(f==="gpt"){
   if(/gptconfig/.test(s+" "+o))return "Model configuration";
   if(/causalselfattention|rotary|window_size|has_ve/.test(s+" "+o))return "Attention & embeddings";
   if(/(^|\s)mlp\b/.test(s+" "+o))return "Feed-forward layers";
   if(/estimate_|num_matmul|kv_bytes|kv_read|num_scaling/.test(s))return "Inference performance";
   if(s==="setup_optimizer")return "Distributed optimizer";
   if(s==="generate")return "Generation engine";
  }
  if(f==="engine"||f==="test_engine"){
   if(/calculator|timeout|eval_with|tool/.test(s+" "+o))return "Calculator tools";
   if(/kvcache|kv_cache|cache/.test(s+" "+o))return "KV cache";
   if(/sample_next|sampling|temperature|top_k/.test(s+" "+o))return "Token sampling";
  }
  if(f==="optim"||f==="test_optim"){
   if(/adamw/.test(s))return "AdamW optimization";
   if(/muon/.test(s)&&!/_reduce_|_compute_|muonadamw/.test(s))return "Muon optimization";
  }
  if(f==="tokenizer"||f==="test_tokenizer"){
   if(/conversation|completion|render|mask/.test(s+" "+o))return "Conversation formatting";
   if(/visualize/.test(s))return "Tokenizer evaluation";
  }
  if(f==="core_eval"){
   if(/render_|batch_|stack_|common_length/.test(s))return "Benchmark prompts";
  }
  if(f==="common"&&p.startsWith("tasks/"))return "Task contracts";
  if(["base_train","chat_sft","chat_rl"].includes(f)){
   if(/get_lr_multiplier|get_muon_momentum|get_weight_decay/.test(s))return "Training schedules";
   if(/disable_fp8/.test(s))return "FP8 computation";
   if(/build_model_meta/.test(s))return "Model configuration";
   if(/get_scaling_params/.test(s))return "Scaling experiments";
   if(/sft_data_generator/.test(s))return "Data packing";
  }
  if(f==="base_eval"&&/place_eval_bundle/.test(s))return "Dataset acquisition";
  if(f==="test_tasks"&&/dataset|hub/.test(s))return "Task datasets";
  return d;
 }
 // Lexical scan: strip strings/comments without shifting line numbers, track bracket and triple-string continuations.
 function maskPython(lines){
  let triple="",depth=0,continued=false;const out=[];
  for(const l of lines){const eligible=!triple&&depth===0&&!continued;let m="",i=0;while(i<l.length){
    if(triple){const at=l.indexOf(triple,i);if(at<0){m+=" ".repeat(l.length-i);i=l.length;break}m+=" ".repeat(at+3-i);i=at+3;triple="";continue}
    let c=l[i];if(c==="#"){m+=" ".repeat(l.length-i);break}
    if(c==="'"||c==='"'){if(l.slice(i,i+3)===c.repeat(3)){triple=c.repeat(3);m+="   ";i+=3;continue}let j=i+1;for(;j<l.length;j++){if(l[j]==="\\"){j++;continue}if(l[j]===c){j++;break}}j=Math.min(j,l.length);m+=" ".repeat(j-i);i=j;continue}
    if("([{".includes(c))depth++;if(")]}".includes(c))depth=Math.max(0,depth-1);m+=c;i++;
   }continued=/\\\s*$/.test(m);out.push({m,eligible,indent:(l.match(/^[ \t]*/)||[""])[0].replace(/\t/g,"    ").length})}return out;
 }
 function extract(p,source){
  const lines=source.split("\n"),last=lines.length-(lines.at(-1)===""?1:0);if(!last)return [];
  let cand=[];
  const add=(i,kind,name,owner="",level=0)=>{if(cand.at(-1)?.i===i)return;cand.push({i,kind,name,owner,level})};
  if(p.endsWith(".py")){
   const masked=maskPython(lines);let owner="",classIndent=null,pending=null;
   for(let i=0;i<last;i++){const x=masked[i],s=x.m.trim(),raw=lines[i].trim();if(!x.eligible||!s)continue;
    if(x.indent===0){if(/^(elif|else|except|finally)\b/.test(s))continue;
      if(s.startsWith("@")){if(pending===null)pending=i;continue}
      const k=s.match(/^(?:async\s+)?(class|def)\s+([A-Za-z_]\w*)/);
      const index=pending??i;pending=null;owner="";classIndent=null;
      if(k){add(index,k[1]==="class"?"type":"method",k[2]);if(k[1]==="class"){owner=k[2];classIndent=4}continue}
      const kind=/^(from\s+\S+\s+import\b|import\s)/.test(s)?"import":/^[A-Za-z_][\w., \[\]'"]*(?::[^=]+)?\s*=(?!=)/.test(s)?"field":/^(if|for|while|with|try|match)\b/.test(s)?"initializer":"declaration";
      const n=s.match(/^([A-Za-z_]\w*)/)?.[1]||"statement";add(index,kind,n);continue
    }
    if(owner&&x.indent===classIndent){
      if(/^(elif|else|except|finally)\b/.test(s))continue;
      if(s.startsWith("@")){if(pending===null)pending=i;continue}
      const k=s.match(/^(?:async\s+)?(def|class)\s+([A-Za-z_]\w*)/);if(k){add(pending??i,k[1]==="class"?"type":"method",k[2],owner,1);pending=null;continue}
      if(/^[A-Za-z_]\w*\s*(?::|=(?!=))/.test(s)){add(pending??i,"field",s.match(/^\w+/)[0],owner,1);pending=null}
    }
   }
   // Attach initial docstrings/comments to the first block and adjacent comment-only runs to following block.
   for(let j=1;j<cand.length;j++){let a=cand[j].i;while(a>cand[j-1].i+1&&(/^\s*#/.test(lines[a-1])||!lines[a-1].trim()))a--;while(a<cand[j].i&&!lines[a].trim())a++;if(a<cand[j].i&&lines[a].trim().startsWith("#"))cand[j].i=a}
   // Group consecutive imports and adjacent top-level assignments, preserving major comment/blank boundaries.
   cand=cand.filter((c,j)=>{if(j===0)return true;const prev=cand[j-1];if(c.kind==="import"&&prev.kind==="import"&&c.level===prev.level)return false;if(c.kind==="field"&&prev.kind==="field"&&c.owner===prev.owner&&c.level===prev.level&&!lines.slice(prev.i,c.i).some(l=>!l.trim()||/^\s*#/.test(l)))return false;return true});
  }else if(p.endsWith(".ipynb")){
   // Raw notebook JSON ranges, one cell per coordinate plus notebook metadata.
   const first=lines.findIndex(l=>/^\s*"cells"\s*:/.test(l));const indent=first>=0?(lines[first].match(/^ */)[0].length+1):2;
   const cellStarts=[];for(let i=first+1;i<last;i++)if(lines[i].trim()==="{"&&(lines[i].match(/^ */)[0].length===indent))cellStarts.push(i);
   if(cellStarts.length){for(let j=0;j<cellStarts.length;j++)add(cellStarts[j],"config",`Notebook cell ${j+1}`);const metadata=lines.findIndex((l,i)=>i>cellStarts.at(-1)&&/^\s*"metadata"\s*:/.test(l)&&(l.match(/^ */)[0].length===indent-1));if(metadata>=0)add(metadata,"config","Notebook metadata")}
   else add(0,"config","Notebook contents")
  }else if(p.endsWith(".toml")){for(let i=0;i<last;i++)if(/^\s*\[.*\]\s*(#.*)?$/.test(lines[i]))add(i,"config",lines[i].trim());if(!cand.length||cand[0].i>0)cand.unshift({i:0,kind:"config",name:"Project metadata",owner:"",level:0})}
  else if(p.endsWith(".sh")){
    // Shell command groups start at top-level comments after blank separators, and at standalone command boundaries.
    let quote=false,continuation=false;for(let i=0;i<last;i++){const l=lines[i],s=l.trim();if(!s)continue;if(i===0){add(i,"config","Shell setup");continue}
    if(!continuation&&!quote&&!/^\s/.test(l)&&!s.startsWith("#")&&!/^(then|do|done|fi|else|elif|esac|[)}])\b/.test(s)&&(!lines[i-1].trim()||/^#/.test(lines[i-1])))add(i,"initializer",s.slice(0,75));
    continuation=/\\\s*$/.test(l);if((l.match(/(?<!\\)"/g)||[]).length%2)quote=!quote;
    }if(!cand.length)add(0,"config","Shell workflow")
  }else add(0,"config",p.split("/").pop());
  if(!cand.length)add(0,"declaration","Module contents");
  cand[0].i=0;
  const out=[];
  for(let j=0;j<cand.length;j++){const c=cand[j],start=c.i+1,end=j+1<cand.length?cand[j+1].i:last;if(end<start)throw Error("Bad boundary "+p+":"+start);let actualEnd=end;while(actualEnd>start&&!lines[actualEnd-1].trim())actualEnd--;const code=lines.slice(start-1,actualEnd).join("\n");const d=classify(p,c.name,c.owner,code,c.kind);
   const name=c.owner?c.owner+"."+c.name:c.name;
   let comment="";
   const doc=code.match(/(?:\n|^)\s*(?:[rRuU])?(?:"""|''')\s*([^\n]{5,150})/);
   const adj=code.split("\n").map(l=>l.trim()).find(l=>/^# [A-Za-z]/.test(l)&&!/^# (Copyright|TODO|NOTE:|https?:)/.test(l));
   if(doc)comment=doc[1].replace(/["']{3}.*$/,"").trim();else if(adj)comment=adj.slice(2).trim();
   if(!comment||comment.length<5||/[{}<>]/.test(comment)) {
    const pretty=c.name.replace(/_/g," ").trim();
    comment=c.kind==="import"?"Imports dependencies used by this module.":c.kind==="type"?`Defines the ${c.name} type.`:c.kind==="method"?`Implements ${pretty||c.name} in ${c.owner||p.split("/").pop()}.`:c.kind==="config"?`Sets ${pretty||"configuration"} for the project.`:c.kind==="field"?`Defines ${pretty||"state"} used by this code.`:`Sets up or runs ${pretty||"this part of the module"}.`;
   }
   comment=comment.replace(/\s+/g," ").slice(0,115);if(!/[.!?]$/.test(comment))comment+=".";
   out.push({start,end:actualEnd,kind:c.kind,name,domain:d,comment,owner:c.owner,symbol:c.name,level:c.level})
  }
  return out;
 }
 const manifest={},all=[],ids=new Set(),issues=[];let coveredNonblank=0,sourceNonblank=0;
 for(const [p,v] of Object.entries(sources)){const upstreamBlob=upstream.find(x=>x.path===p);if(!upstreamBlob||upstreamBlob.sha!==v.sha)throw Error("Pinned blob mismatch "+p);const blocks=extract(p,v.text);if(!blocks.length)throw Error("No blocks "+p);const hist={};for(const b of blocks)hist[b.domain]=(hist[b.domain]||0)+1;let pr=primary(p);if(!hist[pr])pr=Object.keys(hist).sort((a,b)=>hist[b]-hist[a])[0];manifest[p]={primary:pr,layer:layer(p),blocks};const lines=v.text.split("\n");const covered=new Set();for(const b of blocks){const id=p+"#L"+b.start+"-L"+b.end;if(ids.has(id))throw Error("Duplicate "+id);ids.add(id);if(b.start<1||b.end>lines.length||b.start>b.end)throw Error("Invalid range "+id);for(let i=b.start;i<=b.end;i++){if(covered.has(i))throw Error("Overlap "+id);covered.add(i)}all.push({...b,path:p,id,index:all.length,code:lines.slice(b.start-1,b.end).join("\n")})}for(let i=0;i<lines.length;i++)if(lines[i].trim()){sourceNonblank++;if(covered.has(i+1))coveredNonblank++;else issues.push(p+":"+(i+1))}}
 if(issues.length)throw Error("Uncovered nonblank "+issues.slice(0,10).join(","));
 const byPath=Object.fromEntries(Object.keys(manifest).map(p=>[p,all.filter(b=>b.path===p)]));
 const byId=Object.fromEntries(all.map(b=>[b.id,b]));
 const edges=[],edgeSet=new Set(),hard=[],hardSet=new Set();
 function edge(from,to,evidence){if(!from||!to||from.id===to.id)return;let k=from.id+"|"+to.id;if(edgeSet.has(k))return;edgeSet.add(k);edges.push({from:from.id,to:to.id,evidence})}
 function require(before,after,reason){if(!before||!after||before.id===after.id)return;let k=before.id+"|"+after.id;if(hardSet.has(k))return;hardSet.add(k);hard.push({before:before.id,after:after.id,reason})}
 const unresolved=[];let explicitImports=0,localRefs=0,scriptRefs=0;
 for(const [p,bs] of Object.entries(byPath)){
  const imports=bs.filter(b=>b.kind==="import"),tops=new Map(bs.filter(b=>!b.owner&&["method","type","field"].includes(b.kind)).map(b=>[b.symbol,b])),classes=new Map(bs.filter(b=>b.kind==="type"&&!b.owner).map(b=>[b.symbol,b]));
  const aliases=new Map();const mods=new Map();
  for(const b of imports){
   // Parse internal `from module import ...` statements, including parenthesized lists.
   const logical=maskPython(b.code.split("\n")).map(x=>x.m).join("\n").replace(/\\\r?\n/g," ").replace(/\(\s*\n([\s\S]*?)\)/g,(_,x)=>"("+x.replace(/\n/g," ")+")");
   for(const m of logical.matchAll(/^\s*from\s+((?:nanochat|tasks|scripts)\.[\w.]+)\s+import\s+([^\n#]+)/gm)){
    const path=m[1].replace(/\./g,"/")+".py";const target=byPath[path];if(!target){unresolved.push(`${p}:${b.start} module ${m[1]}`);continue}
    for(const spec of m[2].replace(/[()]/g,"").split(",")){const n=spec.trim().match(/^(\w+)(?:\s+as\s+(\w+))?$/);if(!n)continue;const provider=target.find(x=>!x.owner&&x.symbol===n[1])||target.find(x=>!x.owner&&maskPython(x.code.split("\n")).some(l=>l.eligible&&l.indent===0&&((l.m.match(/^([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)(?:\s*:[^=]+)?\s*=(?!=)/)||[])[1]||"").split(",").map(y=>y.trim()).includes(n[1])));if(provider){aliases.set(n[2]||n[1],provider);edge(b,provider,`${p}:${b.start}-${b.end} imports ${m[1]}.${n[1]}`);explicitImports++}else{unresolved.push(`${p}:${b.start} ${m[1]}.${n[1]}`)}}
   }
   for(const m of logical.matchAll(/^\s*import\s+((?:nanochat|tasks|scripts)\.[\w.]+)(?:\s+as\s+(\w+))?/gm)){const path=m[1].replace(/\./g,"/")+".py";if(byPath[path])mods.set(m[2]||m[1],byPath[path])}
  }
  for(const b of bs){
   if(b.kind!=="import")for(const imp of imports)if(imp.start<b.start)require(imp,b,"Earlier module import group");
   if(b.owner&&classes.has(b.owner))require(classes.get(b.owner),b,"Enclosing class definition");
   if(!p.endsWith(".py"))continue;
   if(b.kind==="import")continue;
   const code=maskPython(b.code.split("\n")).map(x=>x.m).join("\n");
   for(const m of code.matchAll(/\b([A-Za-z_]\w*)\s*\(/g)){
    const name=m[1],before=code.slice(Math.max(0,m.index-6),m.index);if(before.endsWith(".")||/\bdef\s*$/.test(before)||/\bclass\s*$/.test(before))continue;
    const to=aliases.get(name)||tops.get(name);if(to&&to.id!==b.id){edge(b,to,`${p}:${b.start+code.slice(0,m.index).split("\n").length-1} calls or constructs ${name}`);localRefs++}
   }
   for(const m of code.matchAll(/\bself\.([A-Za-z_]\w*)\s*\(/g)){const to=bs.find(x=>x.owner===b.owner&&x.symbol===m[1]);if(b.owner&&to&&to.id!==b.id){edge(b,to,`${p}:${b.start+code.slice(0,m.index).split("\n").length-1} references self.${m[1]}()`);localRefs++}}
   for(const [alias,to] of aliases){if(new RegExp("\\b"+alias+"\\b").test(code)){edge(b,to,`${p}:${b.start}-${b.end} references imported ${alias}`)}}
   for(const [alias,target] of mods)for(const m of code.matchAll(new RegExp("\\b"+alias.replace(/\./g,"\\.")+"\\.([A-Za-z_]\\w*)","g"))){const to=target.find(x=>!x.owner&&x.symbol===m[1]);if(to)edge(b,to,`${p}:${b.start+code.slice(0,m.index).split("\n").length-1} references ${alias}.${m[1]}`)}
  }
  // Preserve top-level execution order for script statements, including definitions used in those scripts.
  if(p.startsWith("scripts/")||p.startsWith("runs/")||p.startsWith("dev/")&&p.endsWith(".py")){
   const exec=bs.filter(b=>!b.owner);for(let i=1;i<exec.length;i++)require(exec[i-1],exec[i],"Original top-level script execution sequence")
  }
  if(p.endsWith(".sh"))for(const b of bs)for(const m of b.code.matchAll(/(?:-m\s+)((?:nanochat|scripts|tasks)\.[\w.]+)/g)){const target=byPath[m[1].replace(/\./g,"/")+".py"];if(target){const to=target.find(x=>x.symbol==="main")||target.at(-1);edge(b,to,`${p}:${b.start+b.code.slice(0,m.index).split("\n").length-1} invokes -m ${m[1]}`);scriptRefs++}}
 }
 // Foundation before local package use; task interfaces before task implementations through imports.
 const config=byPath["pyproject.toml"]||[];for(const b of all)if(b.path!=="pyproject.toml"&&b.kind==="import")for(const c of config)require(c,b,"Project dependency configuration precedes imports");
 const priority=[".gitignore",".python-version","pyproject.toml","nanochat/common.py","nanochat/dataset.py","nanochat/tokenizer.py","nanochat/dataloader.py","nanochat/flash_attention.py","nanochat/fp8.py","nanochat/optim.py","nanochat/gpt.py","nanochat/loss_eval.py","nanochat/checkpoint_manager.py","nanochat/execution.py","nanochat/engine.py","tasks/common.py","tasks/arc.py","tasks/gsm8k.py","tasks/humaneval.py","tasks/mmlu.py","tasks/smoltalk.py","nanochat/core_eval.py","scripts/tok_train.py","scripts/tok_eval.py","scripts/base_train.py","scripts/base_eval.py","scripts/chat_sft.py","scripts/chat_rl.py","scripts/chat_eval.py","scripts/chat_cli.py","scripts/infer_bench.py"];
 const rank=p=>{const i=priority.indexOf(p);return i>=0?i: p.startsWith("tests/")?40:p.startsWith("runs/")?50:60};
 const before=new Map(all.map(b=>[b.id,new Set()])),soft=new Map(all.map(b=>[b.id,new Set()]));
 for(const h of hard)before.get(h.after).add(h.before);
 for(const e of edges)soft.get(e.from).add(e.to);
 const done=new Set(),order=[],exceptions=[];while(order.length<all.length){
  const available=all.filter(b=>!done.has(b.id)&&[...before.get(b.id)].every(x=>done.has(x)));
  if(!available.length)throw Error("Hard dependency cycle");
  const ready=available.filter(b=>[...soft.get(b.id)].every(x=>done.has(x)));
  const pool=ready.length?ready:available;
  pool.sort((a,b)=>rank(a.path)-rank(b.path)||Number(b.path===order.at(-1)?.path)-Number(a.path===order.at(-1)?.path)||a.index-b.index);
  const b=pool[0];if(!ready.length)for(const x of soft.get(b.id))if(!done.has(x))exceptions.push({consumer:b.id,provider:x,reason:"Residual static-reference ordering cycle or conflict with structural/script constraints"});
  order.push(b);done.add(b.id)
 }
 const pos=new Map(order.map((b,i)=>[b.id,i]));const violations=hard.filter(h=>pos.get(h.before)>=pos.get(h.after));if(violations.length)throw Error("Hard constraint violation");const residual=edges.filter(e=>pos.get(e.to)>=pos.get(e.from));const initialViolations=edges.filter(e=>byId[e.to].index>=byId[e.from].index).length;
 const phaseLabel=b=>{let r=rank(b.path);return r<3?"Project setup":r<7?"Runtime and data foundations":r<12?"Model and accelerated computation":r<15?"Checkpointing and inference":r<22?"Evaluation tasks and contracts":r<24?"Tokenizer training and evaluation":r<26?"Base model training and evaluation":r<30?"Chat training, evaluation and inference":r===40?"Verification":r===50?"Experiment workflows":"Research and development"};
 const phases=[];for(const b of order){const label=phaseLabel(b);if(phases.at(-1)?.name!==label)phases.push({name:label,ids:[]});phases.at(-1).ids.push(b.id)}
 const events=[],created=new Set();for(const b of order){if(!created.has(b.path)){created.add(b.path);events.push("file:"+b.path)}events.push(b.id)}
 // Validate every forward and reverse event, file creation transitions, exact source range coverage.
 const live=new Set(),files=new Set();for(let i=0;i<events.length;i++){const e=events[i];if(e.startsWith("file:")){const p=e.slice(5);if(files.has(p)||!events[i+1]?.startsWith(p+"#L"))throw Error("File creation transition "+p);files.add(p)}else{const b=byId[e];if(!b||live.has(e)||!files.has(b.path))throw Error("Forward replay "+e);live.add(e)}}if(live.size!==all.length||files.size!==Object.keys(manifest).length)throw Error("Forward counts");for(const e of [...events].reverse()){if(e.startsWith("file:")){const p=e.slice(5);if([...live].some(id=>byId[id].path===p))throw Error("Reverse file still populated");files.delete(p)}else if(!live.delete(e))throw Error("Reverse coordinate "+e)}if(live.size||files.size)throw Error("Reverse counts");
 const active=new Set(all.map(b=>b.domain));const sectionList=sections.map(([title,names])=>[title,names.filter(n=>active.has(n))]).filter(x=>x[1].length);const palette={},descriptions={};let ci=0;for(const [,names] of sectionList)for(const n of names){palette[n]=colors[ci++%colors.length];descriptions[n]=desc[n]}if(Object.keys(palette).length!==active.size)throw Error("Missing domain");
 const counts=Object.fromEntries(Object.keys(palette).map(n=>[n,{blocks:all.filter(b=>b.domain===n).length,primary:Object.values(manifest).filter(f=>f.primary===n).length,members:Object.values(manifest).filter(f=>f.blocks.some(b=>b.domain===n)||f.primary===n).length}]));
 const excluded=upstream.filter(x=>x.type==="blob"&&!sources[x.path]).map(x=>({path:x.path,reason:x.path==="LICENSE"?"Preserved separately as upstream license":x.size===0?"Empty package marker; no source block":x.path==="uv.lock"?"Generated dependency lock; package requirements in pyproject.toml":/\.(png|jpg)$/.test(x.path)?"Binary development image": "Documentation or development notes, not executable implementation"}));
 const audit={revision:rev,tracked:upstream.filter(x=>x.type==="blob").length,files:Object.keys(manifest).length,blocks:all.length,steps:events.length,domains:active.size,sourceNonblank,coveredNonblank,hardConstraints:hard.length,hardViolations:violations.length,edges:edges.length,initialViolations,residual:residual.length,explicitImports,localRefs,scriptRefs,unresolved:[...new Set(unresolved)],fileSwitches:order.filter((b,i)=>i>0&&b.path!==order[i-1].path).length,excluded,counts,kindCounts:Object.fromEntries([...new Set(all.map(b=>b.kind))].map(k=>[k,all.filter(b=>b.kind===k).length]))};
 const mixed=Object.entries(manifest).filter(([p,f])=>new Set(f.blocks.map(b=>b.domain)).size>1);
 const coverage=`# nanochat — Code Coordinate IDE coverage\n\nPinned source: [karpathy/nanochat @ ${rev}](https://github.com/karpathy/nanochat/tree/${rev}). Reconstructed educational sequence, not Git history. MIT-licensed source; license copied separately.\n\n## Inventory and checks\n\n- Tracked files: ${audit.tracked}; included files: ${audit.files}; exclusions: ${excluded.length}.\n- Functional domains: ${audit.domains}; coordinates: ${audit.blocks}; replay events: ${audit.steps} (${audit.files} file creation + ${audit.blocks} block introductions).\n- Nonblank source lines covered: ${coveredNonblank}/${sourceNonblank}. Source paths and upstream blob identifiers matched; ranges valid and non-overlapping. The release was independently checked by recomputing the Git SHA-1 object hash of every embedded source file; all 44 matched. All forward and reverse event transitions validated by the generator.\n- Parser: conservative Python lexical scanner, indentation and string/bracket continuation aware; top-level statements, class headers, direct methods, consecutive import/assignment groups; notebooks use raw JSON cell ranges; shell and TOML use command/section boundaries. Not AST/compiler-complete. Comments are source-derived or short explanatory summaries; nested function bodies remain in enclosing coordinates.\n- Mapped static reference edges: ${edges.length}; initial source-inventory-order violations: ${initialViolations}; residual order exceptions: ${residual.length}; structural/procedural constraints: ${hard.length}, violations: ${violations.length}. File switches: ${audit.fileSwitches}. Import/call resolution is conservative, not a runtime call graph. Dynamic dispatch, indirect calls, external symbols, grouped secondary definitions and aliasing may remain unresolved. ${audit.unresolved.length} recorded internal unresolved references.\n- Browser acceptance: not executed by the generator; requires actual browser verification. No upstream training execution was performed.\n- Block kinds: ${Object.entries(audit.kindCounts).map(([k,n])=>k+": "+n).join(", ")}.\n\n## Domains\n\n| Domain | Coordinates | Primary files | Member files | Responsibility |\n|---|---:|---:|---:|---|\n${Object.entries(counts).map(([n,c])=>`| ${n} | ${c.blocks} | ${c.primary} | ${c.members} | ${desc[n]} |`).join("\n")}\n\n## Exclusions\n\n${excluded.map(x=>`- \`${x.path}\`: ${x.reason}`).join("\n")}\n\n## Mixed-domain files\n\n${mixed.map(([p,f])=>`### ${p} — primary: ${f.primary}\n${f.blocks.map(b=>`- L${b.start}–${b.end}: ${b.name} — ${b.domain}`).join("\n")}`).join("\n\n")}\n\n## Residual dependency ordering exceptions\n\n${residual.length?residual.map(e=>`- \`${e.from}\` before \`${e.to}\`: ${e.evidence}. Residual lexical-reference cycle or conflict with structural/procedural constraints.`).join("\n"):"None among mapped references."}\n\n## Unresolved internal imports\n\n${audit.unresolved.map(x=>"- "+x).join("\n")||"None recorded."}\n\n## Replay phases\n\n${phases.map(p=>`- ${p.name}: ${p.ids.length} coordinates`).join("\n")}\n\n## All included files\n\n| File | Blocks | Layer | Primary domain | Pinned blob |\n|---|---:|---|---|---|\n${Object.entries(manifest).map(([p,f])=>`| ${p} | ${f.blocks.length} | ${f.layer} | ${f.primary} | ${sources[p].sha} |`).join("\n")}\n`;
 const cleanManifest=Object.fromEntries(Object.entries(manifest).map(([p,f])=>[p,{...f,blocks:f.blocks.map(({owner,symbol,level,...b})=>b)}]));
 return {data:{revision:rev,palette,descriptions,layerPalette:layers,layerDescriptions,manifest:cleanManifest,sections:sectionList,phases,edges,constraints:hard,events,audit,previousReplayEvents:[],replayVersion:1},coverage};
};
const sources={};for(const p of fs.readdirSync(__dirname).filter(x=>/^source-\d+\.js$/.test(x)).sort()){const s=fs.readFileSync(path.join(__dirname,p),'utf8');Object.assign(sources,JSON.parse(s.slice(s.indexOf(',{')+1,s.lastIndexOf(');'))));}
const crypto=require('crypto');for(const [p,v] of Object.entries(sources)){const b=Buffer.from(v.text,'utf8');const hash=crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');if(hash!==v.sha)throw Error('Git blob mismatch '+p);}
const {data,coverage}=build(sources,JSON.parse(fs.readFileSync(path.join(__dirname,'upstream-tree.json'),'utf8')),"92d63d4e8bb4df75c3b71618f31ddde2378b2bcd");
const priorV1=JSON.parse(fs.readFileSync(path.join(__dirname,'prior-replay.json'),'utf8'));
const priorV2=JSON.parse(fs.readFileSync(path.join(__dirname,'prior-replay-v2.json'),'utf8'));
const optimized=require('./optimize-replay.cjs')(data,sources,priorV1,priorV2);
fs.writeFileSync(path.join(__dirname,'project-data.js'),'window.NANOCHAT_DATA='+JSON.stringify(optimized.data)+';\n');
// This versioned report preserves the full audit and historical extraction baseline.
const version3Report="## Version 3 — history-informed dependency optimization\n\nSee [history-audit.md](history-audit.md) and [upstream-history.json](upstream-history.json). All 441 commit metadata records through the pinned revision were inspected, plus the initial tree and 11 selected change sets. This remains a reconstructed learning sequence, not a Git-history view. No historical source was mixed into the pinned snapshot.\n\n| Metric | Previous v2 | Revised v3 |\n|---|---:|---:|\n| Source coordinates | 762 | 762 |\n| Files | 44 | 44 |\n| Replay events | 806 | 806 |\n| Functional domains | 40 | 40 |\n| Mapped static edges | 572 | 625 |\n| Structural and procedural constraints | 1661 | 2406 |\n| Violations under expanded structural/procedural audit | 3 | 0 |\n| Violations under expanded static-reference audit | 3 | 0 |\n| File switches between source blocks | 47 | 51 |\n\nThe review added 73 static relationship candidates (including corrected script links), removed 20 coarse shell links, and added 745 structural/procedural prerequisite pairs. 43 explicit typed call sites were checked against pinned source lines. Shell commands now target actual execution blocks, not trailing print or cleanup statements, and commented command examples are excluded. Complete invoked modules precede their shell workflows. Artifact producers and consumers are separately ordered; no execution of training is implied. The four extra file switches are accepted to introduce KV-cache helpers before their attention consumers.\n\n### Previously violated procedural prerequisites\n\n- `scripts/base_train.py#L415-L594` before `nanochat/engine.py#L302-L352`: scripts/base_train.py:478 produces base checkpoint; nanochat/engine.py:312 standalone engine demo loads base. Library methods remain available before training.\n- `scripts/chat_sft.py#L330-L490` before `scripts/chat_rl.py#L73-L74`: scripts/chat_sft.py:395 produces chatsft_checkpoints; scripts/chat_rl.py:74 loads SFT checkpoint for RL.\n- `nanochat/gpt.py#L157-L201` before `nanochat/gpt.py#L203-L268`: nanochat/gpt.py:157-201 creates model state; 203-268 initializes actual tensor weights.\n\n### Previously violated mapped static references\n\n- `nanochat/engine.py#L115-L117` before `nanochat/gpt.py#L84-L128`: nanochat/gpt.py:113: k_cache, v_cache = kv_cache.get_layer_cache(self.layer_idx) → nanochat/engine.py:115-117 (KVCache.get_layer_cache)\n- `nanochat/engine.py#L119-L121` before `nanochat/gpt.py#L84-L128`: nanochat/gpt.py:123: kv_cache.advance(T) → nanochat/engine.py:119-121 (KVCache.advance)\n- `nanochat/engine.py#L111-L113` before `nanochat/gpt.py#L459-L524`: nanochat/gpt.py:467: T0 = 0 if kv_cache is None else kv_cache.get_pos() → nanochat/engine.py:111-113 (KVCache.get_pos)\n\n### Revised replay phases (contiguous runs)\n\n- 01 · Repository and compute foundations: 37 coordinates\n- 02 · Data acquisition and tokenizer: 31 coordinates\n- 03 · Tokenizer training and evaluation: 48 coordinates\n- 04 · Distributed document packing: 4 coordinates\n- 05 · Attention, precision and optimizer kernels: 36 coordinates\n- 06 · Transformer model and model cost helpers: 29 coordinates\n- 07 · Checkpointing, loss and inference library: 29 coordinates\n- 06 · Transformer model and model cost helpers: 2 coordinates\n- 07 · Checkpointing, loss and inference library: 2 coordinates\n- 06 · Transformer model and model cost helpers: 2 coordinates\n- 07 · Checkpointing, loss and inference library: 8 coordinates\n- 08 · Task datasets and reusable evaluation: 80 coordinates\n- 09 · Base model pretraining: 105 coordinates\n- 10 · Standalone base evaluation: 2 coordinates\n- 11 · Supervised fine-tuning and chat evaluation: 73 coordinates\n- 12 · Reinforcement learning: 43 coordinates\n- 13 · Chat inference and performance benchmark: 29 coordinates\n- 14 · Verification: 93 coordinates\n- 15 · Experiment workflows: 44 coordinates\n- 16 · Research and scaling analysis: 65 coordinates\n\nThere are 16 distinct named phases and 20 contiguous runs. Revisits occur when prerequisites cross file boundaries. Dynamic dispatch and indirect references are not exhaustively resolved. Browser-level UI acceptance remains unverified.\n\n### Replay migration and reproducibility\n\n- Version 1 → 3: 807 prefixes verified; at most 392 additional events revealed.\n- Version 2 → 3: 807 prefixes verified; at most 365 additional events revealed.\n- All 806 forward/reverse events, unique IDs, file-creation adjacency and phase coverage checked.\n- Run `node generate-data.cjs` in this directory to regenerate the base extraction, validate Git hashes, apply `optimize-replay.cjs`, and preserve both historical prefix arrays. Data/coverage are versioned; upstream training and real-browser tests were not executed.\n";
const oldMigration='\n## Saved progress migration\n\nVersion 1 replay prefixes map to the smallest version 2 prefix containing every previously introduced event. All 807 prefixes checked; maximum additional events revealed: 392. Stable source IDs are unchanged.\n';
fs.writeFileSync(path.join(__dirname,'coverage.md'),(coverage+oldMigration).replace(/^# nanochat — Code Coordinate IDE coverage\n/,'# nanochat — Code Coordinate IDE coverage\n\n'+version3Report+'\n---\n\n## Version 2 baseline extraction audit (historical)\n\n'));
console.log(JSON.stringify(optimized.data.audit,null,2));
