// Headless Chrome smoke tests. No model keys, provider requests or external page loads.
const {chromium}=require('playwright-core'),fs=require('node:fs'),path=require('node:path'),http=require('node:http'),assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const root=__dirname;
const qa=path.resolve(process.env.IDE_QA_DIR||path.join(root,'qa'));
const assets=JSON.parse(fs.readFileSync(path.join(root,'assets.json'),'utf8'));
// Optional release acceptance against the identical, public GitHub Pages assets.
// All other origins and paths stay blocked, and no application providers are invoked.
const publicBase='https://sabareeshrao.github.io/Coordinates-of-Project/self-critiquing-writer/';
const live=process.env.IDE_LIVE_URL;
if(live&&live!==publicBase+'?v='+assets.version)throw Error('Expected the exact versioned Day 06 Pages URL');
const publicPaths=new Set(['','index.html','coverage.html','history.html',...assets.scripts].map(n=>new URL(n,publicBase).pathname));
const server=http.createServer((req,res)=>{
  const pathname=new URL(req.url,'http://127.0.0.1').pathname;
  const name=pathname==='/'?'index.html':pathname.slice(1);
  if(!['index.html','coverage.html','history.html',...assets.scripts].includes(name)){res.writeHead(404);res.end();return}
  res.setHeader('Content-Type',name.endsWith('.js')?'text/javascript; charset=utf-8':'text/html; charset=utf-8');
  res.end(fs.readFileSync(path.join(root,name)));
});
(async()=>{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  let browser;
  try{
    // Prefer a real installed Playwright Chromium; allow an explicit system executable.
    let executablePath=process.env.CHROMIUM_PATH||process.env.CHROMIUM_EXECUTABLE||chromium.executablePath();
    if(!fs.existsSync(executablePath)){try{executablePath=execFileSync('which',['chromium'],{encoding:'utf8'}).trim()}catch{throw Error('Chromium binary missing. Run npx playwright-core install chromium or set CHROMIUM_PATH.');}}
    const proxy=live&&process.env.IDE_BROWSER_PROXY?{server:process.env.IDE_BROWSER_PROXY}:undefined;
    browser=await chromium.launch({executablePath,headless:true,args:['--no-sandbox'],...(proxy?{proxy}:{})});
    const target=live||'http://127.0.0.1:'+server.address().port+'/';
    fs.mkdirSync(qa,{recursive:true});
    let context=await browser.newContext({viewport:{width:1440,height:900},permissions:['clipboard-read','clipboard-write'],...(proxy?{ignoreHTTPSErrors:true}:{})});
    let page=await context.newPage();
    const errors=[],external=[];
    const protect=async c=>{await c.route('**/*',r=>{const u=new URL(r.request().url());if((live?u.origin===new URL(publicBase).origin&&publicPaths.has(u.pathname):u.hostname==='127.0.0.1')||['data:','blob:','about:'].includes(u.protocol))return r.continue();external.push(u.origin);return r.abort()});};
    await protect(context);page.on('pageerror',e=>errors.push(e.message));page.on('response',r=>{if(r.status()>=400&&/\.js(?:\?|$)/.test(r.url()))errors.push('asset '+r.url()+' '+r.status())});
    await page.goto(target);
    await page.waitForFunction(()=>Boolean(window.CODE_IDE));
    assert.equal(await page.evaluate(()=>window.WRITER_DATA.revision),assets.revision);
    const stats=await page.evaluate(()=>{
      const ide=window.CODE_IDE,d=window.WRITER_DATA,s=window.WRITER_SOURCE_PARTS;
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
      check(!document.getElementById('domainChip').hidden,'scoped responsibility chip');
      check(ide.state.step===selected.number,'scope does not advance');
      document.getElementById('domainToggle').click();
      check(ide.state.scope===null,'return overview');
      check(document.getElementById('domainChip').hidden,'overview must hide responsibility chip');
      let scopes=0;
      for(const domain of Object.keys(d.palette)){
        ide.setStep(d.audit.steps);
        const selected=ide.blocks.find(b=>b.domain===domain);
        ide.choose(selected,{followScope:true});
        if(ide.state.scope!==domain){if(ide.state.scope)document.getElementById('domainToggle').click();document.getElementById('domainToggle').click();}
        check(ide.state.scope===domain,'domain scope '+domain);
        check(ide.state.selected.path===ide.state.activePath,'scope active source '+domain);
        check(!document.getElementById('domainChip').hidden,'scope chip '+domain);
        check(ide.state.step===d.audit.steps,'scope inspection never advances');
        document.getElementById('domainToggle').click();scopes++;
      }
      ide.setStep(0);ide.setAutoExpandDomain(false);
      const expectedFiles=[0],expectedBlocks=[0];
      for(const e of ide.replay){expectedFiles.push(expectedFiles.at(-1)+Number(e.kind==='file'));expectedBlocks.push(expectedBlocks.at(-1)+Number(e.kind==='block'))}
      let transitions=0;
      function verifyEvent(i){
        ide.setStep(i);
        check(ide.state.step===i,'step '+i);
        check(document.getElementById('fileProgress').textContent===expectedFiles[i]+' / '+ide.paths.length+' files introduced','file count '+i);
        check(document.getElementById('status').textContent===expectedBlocks[i]+' / '+ide.blocks.length+' code blocks','block count '+i);
        if(i===0){check(!ide.state.activePath&&!ide.state.selected,'empty at zero');return}
        const e=ide.replay[i-1];check(ide.state.activePath===e.path,'active file '+i);
        if(e.kind==='file'){check(!ide.state.selected&&document.querySelector('.fileCreatedEmpty'),'empty creation '+i)}
        else{
          check(ide.state.selected?.id===e.block.id,'selected ID '+i);
          const lines=document.querySelectorAll('#editor .line.selected:not([hidden])');
          check(lines.length===e.block.end-e.block.start+1&&Number(lines[0].dataset.line)===e.block.start&&Number(lines[lines.length-1].dataset.line)===e.block.end,'exact highlighted range '+i);
        }
      }
      for(let i=1;i<=ide.replay.length;i++){verifyEvent(i);transitions++}
      for(let i=ide.replay.length-1;i>=0;i--){verifyEvent(i);transitions++}
      ide.setAutoExpandDomain(true);ide.setStep(2);
      return {scopes,coordinates:ranges,events:ide.replay.length,files:ide.paths.length,creationChecks:creations,actualDomTransitions:transitions};
    });
    console.log('PASS actual DOM forward and reverse event rendering',stats);
    // Use a fresh history stack for real browser navigation (the creation
    // stress loop deliberately exercises many programmatic step changes).
    await context.close();
    context=await browser.newContext({viewport:{width:1440,height:900},permissions:['clipboard-read','clipboard-write'],...(proxy?{ignoreHTTPSErrors:true}:{})});
    await protect(context);page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));
    await page.goto(target);
    await page.waitForFunction(()=>window.CODE_IDE?.state.step===0);
    await page.locator('#next').click();await page.locator('#next').click();
    await page.waitForFunction(()=>window.CODE_IDE?.state.step===2);
    const expected=await page.evaluate(()=>window.CODE_IDE.excerpt(window.CODE_IDE.state.selected));
    await page.locator('#inlineBlockCopy').click();
    assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),expected,'actual inline clipboard exactness');
    const firstPath=await page.evaluate(()=>window.CODE_IDE.state.activePath);
    await page.locator('#buildStepwiseToggle').click();
    await page.locator('#copyFile').click();
    assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),await page.evaluate(p=>window.WRITER_SOURCE_PARTS[p].text,firstPath),'actual full-file clipboard exactness');
    await page.locator('#buildStepwiseToggle').click();
    await page.locator('#next').click();
    await page.waitForFunction(()=>window.CODE_IDE.state.step===3);
    await page.goBack();await page.waitForFunction(()=>window.CODE_IDE.state.step===2);
    await page.goForward();await page.waitForFunction(()=>window.CODE_IDE.state.step===3);
    await page.reload();await page.waitForFunction(()=>window.CODE_IDE?.state.step===3);
    // Actual mouse/keyboard controls, selection and layout at desktop width.
    await page.locator('#stepNo').fill('2');await page.locator('#stepNo').press('Enter');
    await page.waitForFunction(()=>window.CODE_IDE.state.step===2);
    await page.locator('#fileSearch').focus();await page.keyboard.press('ArrowRight');
    assert.equal(await page.evaluate(()=>window.CODE_IDE.state.step),2,'typing does not replay');
    await page.locator('#fileSearch').blur();await page.keyboard.press('ArrowRight');
    await page.waitForFunction(()=>window.CODE_IDE.state.step===3);
    await page.keyboard.press('ArrowLeft');await page.waitForFunction(()=>window.CODE_IDE.state.step===2);
    const canvas=page.locator('#map'), beforeCanvas=await canvas.boundingBox();
    await page.locator('#legendToggle').click();assert(await page.locator('#colorLegendPanel').isVisible());
    assert.deepEqual(await canvas.boundingBox(),beforeCanvas,'legend overlay does not move canvas');
    await page.keyboard.press('Escape');assert(!(await page.locator('#colorLegendPanel').isVisible()));
    await page.locator('#autoExpandDomainToggle').click();assert.equal(await page.evaluate(()=>window.CODE_IDE.autoExpandDomain),false);
    await page.locator('#autoExpandDomainToggle').click();assert.equal(await page.evaluate(()=>window.CODE_IDE.autoExpandDomain),true);
    // Real pointer drag and wheel; no replay advance.
    const camera=await page.evaluate(()=>window.CODE_IDE.camera);
    await page.mouse.move(beforeCanvas.x+20,beforeCanvas.y+30);await page.mouse.down();
    await page.mouse.move(beforeCanvas.x+85,beforeCanvas.y+65,{steps:4});await page.mouse.up();
    assert.notDeepEqual(await page.evaluate(()=>window.CODE_IDE.camera),camera,'canvas pan');
    const zoomBefore=await page.evaluate(()=>window.CODE_IDE.camera.zoom);
    await page.mouse.wheel(0,-160);
    await page.waitForFunction(z=>window.CODE_IDE.camera.zoom!==z,zoomBefore);
    assert.equal(await page.evaluate(()=>window.CODE_IDE.state.step),2);
    await page.locator('#resetMap').click();
    const rotation=await page.evaluate(()=>window.CODE_IDE.camera.yaw);
    await page.keyboard.down('Shift');await page.mouse.move(beforeCanvas.x+25,beforeCanvas.y+40);await page.mouse.down();
    await page.mouse.move(beforeCanvas.x+85,beforeCanvas.y+70,{steps:4});await page.mouse.up();await page.keyboard.up('Shift');
    assert.notEqual(await page.evaluate(()=>window.CODE_IDE.camera.yaw),rotation,'shift drag rotates map');
    await page.locator('#resetMap').click();
    // Scoped canvas click and double click on actual rendered coordinate.
    await page.evaluate(()=>{const i=window.CODE_IDE;const b=i.blocks.find(x=>i.related(x).length>0&&x.kind==='method');i.setStep(b.number)});
    const inspectedStep=await page.evaluate(()=>window.CODE_IDE.state.step);
    await page.locator('#domainToggle').click();
    const coordinate=await page.evaluate(()=>{const ide=window.CODE_IDE;ide.draw();const p=ide.hits.find(x=>x.b?.id===ide.state.selected?.id&&!x.connectionBadge);return p?{x:p.x,y:p.y,id:p.b.id}:null});
    assert(coordinate,'selected coordinate has hit target');
    const cb=await canvas.boundingBox();
    await page.mouse.click(cb.x+coordinate.x,cb.y+coordinate.y);
    assert.equal(await page.evaluate(()=>window.CODE_IDE.state.selected.id),coordinate.id);
    assert.equal(await page.evaluate(()=>window.CODE_IDE.state.trace),null,'single click no trace');
    await page.mouse.dblclick(cb.x+coordinate.x,cb.y+coordinate.y);
    assert.equal(await page.evaluate(()=>window.CODE_IDE.state.trace),coordinate.id,'double click trace');
    await page.locator('#traceClear').click();assert.equal(await page.evaluate(()=>window.CODE_IDE.state.trace),null);
    await page.locator('#connectionToggle').click();assert(await page.evaluate(()=>window.CODE_IDE.state.connectionEnabled));
    await page.locator('#next').click();await page.waitForFunction(n=>window.CODE_IDE.state.step===n+1,inspectedStep);
    await page.locator('#connectionToggle').click();
    // Search must preserve introduced row identity. Resize both splitters with real pointer.
    await page.evaluate(()=>{window.CODE_IDE.setStep(window.WRITER_DATA.audit.steps);window.CODE_IDE.draw()});
    await page.locator('#fileSearch').fill('contracts.py');
    assert(await page.locator('#fileList .file[title^="src/technical_writer/contracts.py ·"]').isVisible());
    await page.locator('#fileSearch').fill('');
    for(const [selector,delta] of [['#splitter',-70],['#explorerSplitter',30]]){
      const el=page.locator(selector),b=await el.boundingBox();assert(b);
      await page.mouse.move(b.x+b.width/2,b.y+b.height/2);await page.mouse.down();await page.mouse.move(b.x+b.width/2+delta,b.y+b.height/2,{steps:4});await page.mouse.up();
      const after=await el.boundingBox();assert(Math.abs(after.x-b.x)>3,selector+' changed position');
    }
    await page.locator('#toggleFiles').click();assert(!(await page.locator('#explorer').isVisible()));
    await page.locator('#toggleFiles').click();assert(await page.locator('#explorer').isVisible());
    // Real browser clipboard for every indexed block, through the actual toolbar
    // handler. The source range helper is separately checked against pinned bytes.
    const copied=await page.evaluate(async()=>{
      const ide=window.CODE_IDE,btn=document.getElementById('copyBlock');
      const n=ide.state.step;let count=0;
      for(const block of ide.blocks){
        ide.choose(block);if(btn.disabled)throw Error('copy disabled '+block.id);
        await btn.onclick();
        if(await navigator.clipboard.readText()!==ide.excerpt(block))throw Error('clipboard mismatch '+block.id);
        if(ide.state.step!==n)throw Error('copy changed replay');
        count++;
      }
      return count;
    });
    assert.equal(copied,stats.coordinates,'each coordinate real clipboard');console.log('PASS actual browser clipboard',copied);
    // Restore final event and check inline geometry at a small selected range.
    await page.evaluate(()=>window.CODE_IDE.setStep(window.WRITER_DATA.audit.steps));
    const geo=await page.evaluate(()=>{
      const el=document.querySelector('#editor'),b=document.querySelector('#inlineBlockCopy'),lines=[...el.querySelectorAll('.line.selected:not([hidden])')];
      if(!lines.length||b.hidden)return null;
      const top=Math.max(lines[0].getBoundingClientRect().top,el.getBoundingClientRect().top);
      const bottom=Math.min(lines.at(-1).getBoundingClientRect().bottom,el.getBoundingClientRect().top+el.clientHeight);
      const rect=b.getBoundingClientRect();return {inset:rect.top-top,inside:rect.bottom<=bottom+1};
    });
    assert(geo&&Math.abs(geo.inset-4)<=1&&geo.inside,'inline-copy visible highlight geometry');
    await page.screenshot({path:path.join(qa,'desktop.png')});
    await page.setViewportSize({width:800,height:720});
    await page.waitForTimeout(150);
    const narrow=await page.evaluate(()=>({canvas:document.querySelector('#map').clientWidth,editor:document.querySelector('#editor').clientWidth,replay:window.CODE_IDE.state.step,body:document.body.scrollWidth,viewport:innerWidth}));
    assert(narrow.canvas>80&&narrow.editor>80&&narrow.replay===stats.events&&narrow.body<=narrow.viewport+1,'narrow viewport usable without horizontal document overflow: '+JSON.stringify(narrow));
    for(const sel of ['#copyBlock','#copyFile','#buildStepwiseToggle','#legendToggle','#domainToggle','#resetMap']){
      const bounds=await page.locator(sel).boundingBox();assert(bounds&&bounds.x>=-1&&bounds.x+bounds.width<=narrow.viewport+1,'narrow reachable '+sel+' '+JSON.stringify(bounds));
    }
    await page.locator('#legendToggle').click();assert(await page.locator('#colorLegendPanel').isVisible());
    await page.keyboard.press('Escape');
    await page.locator('#prev').click();await page.waitForFunction(n=>window.CODE_IDE.state.step===n-1,stats.events);
    await page.locator('#next').click();await page.waitForFunction(n=>window.CODE_IDE.state.step===n,stats.events);
    await page.screenshot({path:path.join(qa,'narrow.png')});
    // New first-version application: reject incompatible persisted identities.
    const invalid=await page.evaluate(()=>window.CODE_IDE.migrateReplaySnapshot({tag:'other-project',replayVersion:1,step:999}));
    assert.equal(invalid,null);
    // Real connection list inspection with a future target, and Copy Built
    // excludes the preview even while the selected future block is copyable.
    await page.setViewportSize({width:1440,height:900});
    const targetCase=await page.evaluate(()=>{
      const ide=window.CODE_IDE;
      const origin=ide.blocks.find(b=>ide.related(b).some(x=>x.number>b.number&&x.path!==b.path&&ide.builtFileText(x.path,b.number)));
      if(!origin)return null;ide.setStep(origin.number);ide.enterConnectionMode();
      const neighbor=ide.related(origin).find(x=>x.number>origin.number&&x.path!==origin.path&&ide.builtFileText(x.path,origin.number));
      return {origin:origin.id,neighbor:neighbor.id,step:origin.number};
    });
    assert(targetCase);
    await page.locator('.connectionPane summary').click();
    const expectedLabel=await page.evaluate(id=>{const b=window.CODE_IDE.blocks.find(x=>x.id===id);return b.path.split('/').pop()+' · '+b.name+' · L'+b.start+' [future · read only]'},targetCase.neighbor);
    await page.locator('#connections button').filter({hasText:expectedLabel}).click();
    assert.equal(await page.evaluate(()=>window.CODE_IDE.state.step),targetCase.step);
    assert.equal(await page.evaluate(()=>window.CODE_IDE.state.connectionOrigin),targetCase.origin);
    assert.equal(await page.evaluate(()=>window.CODE_IDE.state.selected.id),targetCase.neighbor);
    await page.locator('#copyFile').click();
    assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),await page.evaluate(()=>{const i=window.CODE_IDE;return i.builtFileText(i.state.activePath,i.state.step)}));
    await page.locator('#copyBlock').click();
    assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),await page.evaluate(()=>window.CODE_IDE.excerpt(window.CODE_IDE.state.selected)));
    await page.locator('#connectionToggle').click();
    // Show a representative actual graph source and all-domain summary.
    await page.evaluate(()=>{const i=window.CODE_IDE;i.setStep(window.WRITER_DATA.audit.steps);if(i.state.scope)document.querySelector('#domainToggle').click();i.setAutoExpandDomain(false);document.querySelector('#resetMap').click()});
    await page.waitForTimeout(200);
    await page.screenshot({path:path.join(qa,'overview.png')});
    await page.evaluate(()=>{const i=window.CODE_IDE;const b=i.blocks.find(x=>x.path.endsWith('/graph.py')&&x.name==='compile_writer');i.choose(b);if(i.state.scope!==b.domain)document.querySelector('#domainToggle').click();document.querySelector('#resetMap').click();i.choose(b)});
    await page.waitForTimeout(200);
    await page.screenshot({path:path.join(qa,'writer-graph.png')});
    await page.setViewportSize({width:390,height:844});
    await page.waitForTimeout(250);
    if(await page.locator('#explorer').isVisible())await page.locator('#toggleFiles').click();
    const mobile=await page.evaluate(()=>({canvas:document.querySelector('#map').clientWidth,editor:document.querySelector('#editor').clientWidth,body:document.documentElement.scrollWidth,viewport:innerWidth,step:window.CODE_IDE.state.step}));
    assert(mobile.canvas>=80&&mobile.editor>=100&&mobile.body<=mobile.viewport+1,JSON.stringify(mobile));
    await page.screenshot({path:path.join(qa,'mobile.png')});
    assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
    const audit={status:'passed',target,sourceRevision:assets.revision,version:assets.version,browser:browser.version(),...stats,clipboardChecks:copied,desktopAndNarrow:true,mobile,external,errors,legacyReleases:0,
      screenshots:['desktop.png','narrow.png','overview.png','writer-graph.png','mobile.png']};
    fs.writeFileSync(path.join(qa,'browser-audit.json'),JSON.stringify(audit,null,2)+'\n');
    console.log('PASS real Chromium acceptance',audit);
  }finally{if(browser)await browser.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
