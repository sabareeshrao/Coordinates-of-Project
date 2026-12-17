/* Real local Streamlit + Chromium acceptance, never a generated screenshot.
 * Usage: node tools/browser_batch07.cjs /path/to/evidence
 * Optional CHROMIUM_EXECUTABLE for an installed compatible browser. */
const { chromium } = require('playwright-core');
const { spawn } = require('node:child_process');
const fs = require('node:fs/promises');
const os = require('node:os');
const path = require('node:path');
const assert = require('node:assert/strict');
const { createHash } = require('node:crypto');

const root = path.resolve(__dirname, '..');
const out = path.resolve(process.argv[2] || path.join(root, 'runtime/browser-smoke'));
const sha = data => createHash('sha256').update(data).digest('hex');
const pause = ms => new Promise(r => setTimeout(r,ms));
const button = (p, name) => p.getByRole('button', {name, exact:true});
const text = (p, name) => p.getByText(name, {exact:true});
const ready = (p, name) => p.getByText(name,{exact:false}).first().waitFor({state:'visible',timeout:60000});
async function download(p, name, file) {
  const d = p.waitForEvent('download');
  await button(p,name).click();
  const downloaded = await d;
  await downloaded.saveAs(path.join(out,file));
  return fs.readFile(path.join(out,file));
}
async function chooseView(p, name) {
  await text(p,name).first().click();
}
async function run() {
  await fs.mkdir(out,{recursive:true});
  const storage = await fs.mkdtemp(path.join(os.tmpdir(),'day06-browser-'));
  const port = 18517;
  const url = 'http://127.0.0.1:'+port;
  const env = {...process.env, DAY06_UI_RUNTIME:storage, OPENAI_API_KEY:'', TAVILY_API_KEY:'',
    ANTHROPIC_API_KEY:'', FIREWORKS_API_KEY:'', LANGSMITH_TRACING:'false', LANGCHAIN_TRACING_V2:'false',
    LANGCHAIN_TRACING:'false', STREAMLIT_BROWSER_GATHER_USAGE_STATS:'false'};
  const server = spawn('uv',['run','--locked','--no-sync','streamlit','run','app.py','--server.port',String(port),
    '--server.address','127.0.0.1','--server.headless','true'],{cwd:root,env,detached:true,stdio:['ignore','pipe','pipe']});
  const logs=[];server.stdout.on('data',d=>logs.push(d.toString()));server.stderr.on('data',d=>logs.push(d.toString()));
  let browser;
  try {
    for(let i=0;i<100;i++){try{if((await fetch(url+'/_stcore/health')).ok)break;}catch{};if(i===99)throw Error('Server did not become healthy');await pause(500);}
    const options={args:['--no-sandbox','--disable-dev-shm-usage']};
    if(process.env.CHROMIUM_EXECUTABLE) options.executablePath=process.env.CHROMIUM_EXECUTABLE;
    browser=await chromium.launch(options);
    let errors=[],external=[],failed=[];
    async function pageFor(width,height) {
      const c=await browser.newContext({viewport:{width,height},acceptDownloads:true});
      await c.route('**/*',async route=>{
        const u=new URL(route.request().url());
        if(u.origin===url || ['data:','blob:','about:'].includes(u.protocol))return route.continue();
        external.push(u.origin);return route.abort();
      });
      const p=await c.newPage();
      p.on('pageerror',e=>errors.push(e.message));
      p.on('requestfailed',r=>{if(!['net::ERR_ABORTED'].includes(r.failure()?.errorText))failed.push(r.failure()?.errorText);});
      await p.goto(url,{waitUntil:'domcontentloaded'});
      await ready(p,'Technical Writer Lab');
      await button(p,'Run writer').waitFor({state:'visible'});
      return [c,p];
    }
    const [c,p]=await pageFor(1440,1000);
    await ready(p,'OFFLINE · SCRIPTED');
    await p.screenshot({path:path.join(out,'desktop-input.png')});
    await button(p,'Run writer').click();
    await ready(p,'Writer finalized · diminishing returns');
    await ready(p,'Best evaluated draft');await ready(p,'Round 0');
    await ready(p,'Five-criterion rubric');
    await p.screenshot({path:path.join(out,'desktop-result.png')});
    const json=await download(p,'Download run JSON','desktop-run.json');
    const md=await download(p,'Download selected Markdown','desktop-selected.md');
    const run=JSON.parse(json).workspace, g=run.run.graph;
    assert.equal(g.report.task_id,'T01');assert.equal(g.report.selected_round,0);
    assert.equal(g.report.drafts.length,2);assert.equal(run.judged.length,2);
    assert.equal(run.run.usage.provider_attempts,0);
    assert.equal(g.report.stop_reason,'diminishing_returns');
    assert.match(md.toString(),/Round 0/);
    await text(p,'Revision 1').first().click();
    await ready(p,'Compare adjacent drafts');await ready(p,'Unified diff');
    await p.getByRole('tab',{name:'Evidence',exact:true}).click();
    const link=p.getByRole('link',{name:'Open candidate source'}).first();
    await link.waitFor({state:'visible'});
    const href=await link.getAttribute('href');assert.match(href,/^https:\/\//);
    await p.getByRole('tab',{name:'Revision log',exact:true}).click();
    await ready(p,'Compare adjacent drafts');
    await p.getByText('Compare adjacent drafts',{exact:true}).scrollIntoViewIfNeeded();
    await p.screenshot({path:path.join(out,'desktop-comparison.png')});
    await chooseView(p,'Lesson memory');
    await p.getByRole('heading',{name:'Lesson memory',exact:true}).waitFor();
    await button(p,'Freeze current snapshot').click();
    await ready(p,'Frozen snapshot saved:');
    const snapshot=await download(p,'Download frozen snapshot','desktop-frozen.json');
    assert.equal(JSON.parse(snapshot).lessons.length,0);
    await p.screenshot({path:path.join(out,'desktop-memory.png')});
    await chooseView(p,'Experiments');
    await ready(p,'Evaluation results');await ready(p,'Human calibration Pending');
    const experiment=await download(p,'Download experiment results JSON','desktop-experiment.json');
    assert.equal(JSON.parse(experiment).runs,70);
    await p.getByRole('heading',{name:'Evaluation results'}).scrollIntoViewIfNeeded();
    await p.screenshot({path:path.join(out,'desktop-evaluation.png')});
    await chooseView(p,'Writer');
    await text(p,'LIVE').first().click();
    await ready(p,'LIVE · REVIEW REQUIRED');
    assert.equal(await button(p,'Run writer').isDisabled(),true);
    await text(p,'OFFLINE').first().click();
    await ready(p,'OFFLINE · SCRIPTED');
    assert.equal(await button(p,'Run writer').isEnabled(),true);
    await c.close();
    const [mc,m]=await pageFor(390,844);
    // Native mobile sidebar can overlay the main content; close it before interacting.
    const collapse=m.locator('[data-testid="stSidebarCollapseButton"] button');
    if(await collapse.isVisible())await collapse.click();
    await button(m,'Run writer').click();
    await ready(m,'Writer finalized · diminishing returns');
    await ready(m,'Best evaluated draft');
    const dimensions=await m.evaluate(()=>({viewport:window.innerWidth,
      document:document.documentElement.scrollWidth,
      main:document.querySelector('[data-testid="stMain"]')?.clientWidth,
      mainScroll:document.querySelector('[data-testid="stMain"]')?.scrollWidth}));
    assert.ok(dimensions.document<=dimensions.viewport+2,JSON.stringify(dimensions));
    assert.ok(dimensions.mainScroll<=dimensions.main+2,JSON.stringify(dimensions));
    await button(m,'Download run JSON').waitFor({state:'visible'});
    await button(m,'Download selected Markdown').waitFor({state:'visible'});
    await m.getByRole('heading',{name:'Best evaluated draft'}).evaluate(el=>el.scrollIntoView({block:'center'}));
    await pause(500);
    await m.screenshot({path:path.join(out,'mobile-result.png')});
    await button(m,'Download run JSON').focus();
    const focus=await m.evaluate(()=>document.activeElement?.textContent?.trim());
    assert.match(focus,/Download run JSON/);
    const mobileJson=await download(m,'Download run JSON','mobile-run.json');
    assert.equal(JSON.parse(mobileJson).workspace.run.usage.provider_attempts,0);
    await mc.close();
    assert.deepEqual(errors,[]);assert.deepEqual(external,[]);assert.deepEqual(failed,[]);
    const audit={schema_version:1,status:'passed',browser:browser.version(),loopback:true,
      desktop:{width:1440,height:1000,checks:['actual writer','score rubric','adjacent unified diff','source link',
        'revision log','memory freeze','evaluation report','live admission block','JSON and Markdown download']},
      mobile:{width:390,height:844,dimensions,checks:['actual writer','no horizontal page overflow','keyboard focus','JSON download']},
      external_origins:external,page_errors:errors,failed_requests:failed,real_provider_attempts:0,
      downloads:{'desktop-run.json':sha(json),'desktop-selected.md':sha(md),'desktop-frozen.json':sha(snapshot),
        'desktop-experiment.json':sha(experiment),'mobile-run.json':sha(mobileJson)}};
    await fs.writeFile(path.join(out,'browser-audit.json'),JSON.stringify(audit,null,2)+'\n');
    console.log(JSON.stringify(audit,null,2));
  } finally {
    await browser?.close();
    try{process.kill(-server.pid,'SIGTERM');}catch{}
    await fs.writeFile(path.join(out,'streamlit.log'),logs.join(''));
    await fs.rm(storage,{recursive:true,force:true});
  }
}
run().catch(err=>{console.error(err);process.exitCode=1;});
