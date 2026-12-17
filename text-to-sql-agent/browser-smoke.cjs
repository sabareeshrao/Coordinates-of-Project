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
    // Prefer a real installed Playwright Chromium; allow an explicit system executable.
    let executablePath=process.env.CHROMIUM_PATH||chromium.executablePath();
    if(!fs.existsSync(executablePath)){try{executablePath=execFileSync('which',['chromium'],{encoding:'utf8'}).trim()}catch{throw Error('Chromium binary missing. Run npx playwright-core install chromium or set CHROMIUM_PATH.');}}
    browser=await chromium.launch({executablePath,headless:true,args:['--no-sandbox']});
    fs.mkdirSync(path.join(root,'qa'),{recursive:true});
    let context=await browser.newContext({viewport:{width:1440,height:900},permissions:['clipboard-read','clipboard-write']});
    let page=await context.newPage();
    const errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('response',r=>{if(r.status()>=400&&/\.js(?:\?|$)/.test(r.url()))errors.push('asset '+r.url()+' '+r.status())});
    await page.goto('http://127.0.0.1:'+server.address().port+'/');
    await page.waitForFunction(()=>Boolean(window.CODE_IDE));
    const stats=await page.evaluate(()=>{
      const ide=window.CODE_IDE,d=window.TEXTTOSQL_DATA,s=window.TEXTTOSQL_SOURCE_PARTS;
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
        check(ide.excerpt(block)===s[block.path].text.split('\n').slice(block.start-1,block.end).join('\n'),'exact block copy range '+block.id);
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
      let creations=0;
      for(const p of ide.paths){
        const first=ide.firstFileStep.get(p);
        ide.setStep(first);
        check(ide.state.activePath===p&&!ide.state.selected,'creation empty '+p);
        check(document.querySelector('.fileCreatedEmpty'),'empty editor at '+p);
        const row=[...document.querySelectorAll('#fileList .file')].find(e=>e.title.startsWith(p+' · '));
        check(row&&!row.hidden,'created file visible '+p);
        check(row.style.getPropertyValue('--file-layer-color')===d.layerPalette[ide.technicalLayer(p)],'file layer color '+p);
        ide.setStep(first+1);
        check(ide.state.selected?.path===p,'first block follows creation '+p);
        check(row.isConnected&&!row.hidden,'stable row after first block '+p);
        ide.setStep(first-1);
        check(row.hidden,'rewind removes created row '+p);
        creations++;
      }
      ide.setStep(d.audit.steps);
      const mixed=ide.paths.find(p=>ide.fileDomains(p).length>1);
      const row=[...document.querySelectorAll('#fileList .file')].find(e=>e.title.startsWith(mixed+' · '));
      const before=row.style.getPropertyValue('--file-layer-color');
      document.getElementById('fileDomainToggle').click();
      check(row.isConnected&&row.querySelector('.multiDomainMark')&&row.style.getPropertyValue('--file-layer-color')===before,'mixed-domain marker preserves layer and row');
      document.getElementById('fileDomainToggle').click();
      const selected=ide.blocks.find(b=>ide.related(b).length>0);
      ide.setStep(selected.number);
      document.getElementById('domainToggle').click();
      check(ide.state.scope===selected.domain,'scope isolates selected domain');
      check(ide.state.step===selected.number,'scope does not advance');
      document.getElementById('domainToggle').click();
      check(ide.state.scope===null,'return overview');
      ide.setStep(2);
      return {coordinates:ranges,events:ide.replay.length,files:ide.paths.length,creationChecks:creations};
    });
    // Use a fresh history stack for real browser navigation (the creation
    // stress loop deliberately exercises many programmatic step changes).
    await context.close();
    context=await browser.newContext({viewport:{width:1440,height:900},permissions:['clipboard-read','clipboard-write']});
    page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
    await page.goto('http://127.0.0.1:'+server.address().port+'/');
    await page.waitForFunction(()=>window.CODE_IDE?.state.step===0);
    await page.locator('#next').click();await page.locator('#next').click();
    await page.waitForFunction(()=>window.CODE_IDE?.state.step===2);
    const expected=await page.evaluate(()=>window.CODE_IDE.excerpt(window.CODE_IDE.state.selected));
    await page.locator('#inlineBlockCopy').click();
    assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),expected,'actual inline clipboard exactness');
    const firstPath=await page.evaluate(()=>window.CODE_IDE.state.activePath);
    await page.locator('#buildStepwiseToggle').click();
    await page.locator('#copyFile').click();
    assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),await page.evaluate(p=>window.TEXTTOSQL_SOURCE_PARTS[p].text,firstPath),'actual full-file clipboard exactness');
    await page.locator('#buildStepwiseToggle').click();
    await page.locator('#next').click();
    await page.waitForFunction(()=>window.CODE_IDE.state.step===3);
    await page.goBack();await page.waitForFunction(()=>window.CODE_IDE.state.step===2);
    await page.goForward();await page.waitForFunction(()=>window.CODE_IDE.state.step===3);
    await page.reload();await page.waitForFunction(()=>window.CODE_IDE?.state.step===3);
    await page.evaluate(()=>{window.CODE_IDE.setStep(window.TEXTTOSQL_DATA.audit.steps);window.CODE_IDE.draw()});
    await page.screenshot({path:path.join(root,'qa','desktop.png')});
    await page.setViewportSize({width:800,height:720});
    await page.waitForTimeout(150);
    await page.screenshot({path:path.join(root,'qa','narrow.png')});
    // Import each real prior localStorage namespace into a new browser context.
    const legacy=JSON.parse(fs.readFileSync(path.join(root,'legacy-preview-index.json'),'utf8'));
    for(const [version,old] of Object.entries(legacy)){
      const oldStep=40,oid=old.events.slice(0,oldStep).filter(e=>!e.startsWith('file:')).at(-1),p=oid.split('#L')[0];
      const b=old.blocks[p].find(b=>p+'#L'+b.start+'-L'+b.end===oid);
      const c=await browser.newContext({viewport:{width:1100,height:800}});const q=await c.newPage();q.on('pageerror',e=>errors.push(e.message));
      await q.addInitScript(({tag,oid,p,b,oldStep,originalReplayVersion})=>{
        const legacyKey=tag.startsWith('batch6-')?'text-to-sql-agent.code-ide.resume.batch6.'+tag.slice(7):'text-to-sql-agent.code-ide.resume.'+tag;
        localStorage.setItem(legacyKey,JSON.stringify({tag:'text-to-sql-agent-code-ide-'+tag,replayVersion:originalReplayVersion,step:oldStep,selected:oid,activePath:p,tabs:[p],scope:b.domain,connectionEnabled:false,camera:{yaw:0,pitch:0,zoom:1,panX:0,panY:0}}));
      },{tag:old.tag,oid,p,b,oldStep,originalReplayVersion:old.originalReplayVersion});
      await q.goto('http://127.0.0.1:'+server.address().port+'/');await q.waitForFunction(()=>Boolean(window.CODE_IDE));
      const outcome=await q.evaluate(({version,oldStep,oid})=>{
        const d=window.TEXTTOSQL_DATA,ide=window.CODE_IDE,pos=new Map(d.events.map((e,i)=>[e,i+1]));
        return {step:ide.state.step,expected:Math.max(...d.legacyReplayEvents[version].slice(0,oldStep).map(e=>pos.get(e))),selected:ide.state.selected?.id,expectedId:d.legacyIdMap[version][oid]};
      },{version,oldStep,oid});
      assert.equal(outcome.step,outcome.expected);assert.equal(outcome.selected,outcome.expectedId);await c.close();
    }
    assert.deepEqual(errors,[]);
    console.log('PASS real Chrome smoke',stats);
  }finally{if(browser)await browser.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
