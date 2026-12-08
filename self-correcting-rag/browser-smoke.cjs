// Headless Chrome smoke tests. No model keys, provider requests or external page loads.
const {chromium}=require('playwright-core'),fs=require('node:fs'),path=require('node:path'),http=require('node:http'),assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const root=__dirname;
const server=http.createServer((req,res)=>{
  const pathname=new URL(req.url,'http://127.0.0.1').pathname;
  const name=pathname==='/'?'index.html':pathname.slice(1);
  if(!['index.html','code-ide.js','project-data.js','source-01.js','coverage.html'].includes(name)){res.writeHead(404);res.end();return}
  res.setHeader('Content-Type',name.endsWith('.js')?'text/javascript; charset=utf-8':'text/html; charset=utf-8');
  res.end(fs.readFileSync(path.join(root,name)));
});
(async()=>{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  let browser;
  try{
    const executablePath=execFileSync('which',['google-chrome'],{encoding:'utf8'}).trim();
    browser=await chromium.launch({executablePath,headless:true,args:['--no-sandbox']});
    fs.mkdirSync(path.join(root,'qa'),{recursive:true});
    const page=await browser.newPage({viewport:{width:1440,height:900}});
    const errors=[];page.on('pageerror',e=>errors.push(e.message));
    await page.goto('http://127.0.0.1:'+server.address().port+'/');
    await page.waitForFunction(()=>Boolean(window.CODE_IDE));
    const stats=await page.evaluate(()=>{
      const ide=window.CODE_IDE,d=window.SELFCORRECTING_DATA,s=window.SELFCORRECTING_SOURCE_PARTS;
      const check=(ok,label)=>{if(!ok)throw Error(label)};
      check(ide.blocks.length===d.audit.blocks,'coordinate count');
      check(ide.replay.length===d.audit.steps,'event count');
      for(const [p,entry] of Object.entries(s)){
        check(ide.builtFileText(p,d.audit.steps)===entry.text,'final source mismatch '+p);
        const first=ide.firstFileStep.get(p);
        check(ide.builtFileText(p,first)==='','creation must be empty '+p);
      }
      let ranges=0;
      for(const block of ide.blocks){
        const previous=ide.editorLineMask(block.path,block.number-1),current=ide.editorLineMask(block.path,block.number);
        for(let line=block.start-1;line<block.end;line++){
          check(current[line]===1,'not revealed '+block.id);
          if(s[block.path].text.split('\n')[line].trim())check(previous[line]===0,'early reveal '+block.id);
        }
        ranges++;
      }
      for(const [version,legacy] of Object.entries(d.legacyReplayEvents||{})){
        let max=0;const pos=new Map(d.events.map((e,i)=>[e,i+1]));
        for(let i=0;i<=legacy.length;i++){if(i)max=Math.max(max,pos.get(legacy[i-1]));const migrated=ide.migrateReplaySnapshot({replayVersion:Number(version),step:i,selected:null});check(migrated.step===max,'legacy prefix '+i)}
        for(const [oldId,newId] of Object.entries(d.legacyIdMap[version])){const migrated=ide.migrateReplaySnapshot({replayVersion:Number(version),step:legacy.length,selected:oldId});check(migrated.selected===newId,'legacy selection '+oldId)}
      }
      ide.setStep(0);
      check(ide.state.step===0&&!ide.state.activePath,'restart must clear selection');
      ide.setStep(1);
      check(ide.state.activePath&&!ide.state.selected,'file creation must open empty tab');
      check(ide.creationGroupAt(1)!==null,'creation marker');
      ide.enterConnectionMode();
      check(ide.state.connectionEnabled&&!ide.state.connectionOrigin,'empty creation has no overlay origin');
      ide.setStep(2);
      check(ide.state.selected&&ide.state.connectionOrigin,'next builds and updates overlay');
      const origin=ide.state.connectionOrigin;
      const future=ide.blocks.find(b=>b.number>2);
      ide.choose(future);
      check(ide.state.step===2&&ide.state.connectionOrigin===origin,'inspection must not advance or change origin');
      ide.exitConnectionMode();
      ide.setStep(d.audit.steps);
      check(ide.state.step===d.audit.steps,'final event');
      ide.closeAllTabs();
      check(ide.state.tabs.length===0&&ide.state.step===d.audit.steps,'close tabs must preserve progress');
      ide.setStep(d.audit.steps-1);
      ide.setStep(d.audit.steps);
      ide.setBuildStepwise(false);
      ide.setBuildStepwise(true);
      return {coordinates:ranges,events:ide.replay.length,files:ide.paths.length};
    });
    await page.screenshot({path:path.join(root,'qa','desktop.png')});
    await page.setViewportSize({width:800,height:720});
    await page.waitForTimeout(150);
    await page.screenshot({path:path.join(root,'qa','narrow.png')});
    assert.deepEqual(errors,[]);
    console.log('PASS real Chrome smoke',stats);
  }finally{if(browser)await browser.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
