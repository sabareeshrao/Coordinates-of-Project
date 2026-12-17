// Actual local Streamlit browser demo. Test-only scripted model, no provider calls.
const {chromium}=require('playwright-core'),{spawn}=require('node:child_process');
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const root=__dirname, project=path.join(root,'project'), qa=path.join(root,'qa');
const key=crypto.randomBytes(32).toString('hex');
const env={...process.env,COORDINATE_QA_ONLY:'1',ANALYTICS_API_KEY:key,ANALYTICS_API_URL:'http://127.0.0.1:18765',OPENAI_API_KEY:'',LANGSMITH_TRACING:'false',LANGCHAIN_TRACING_V2:'false'};
const children=[];
function launch(args,log){
  const fd=fs.openSync(path.join(qa,log),'w');
  const child=spawn('uv',['run','--locked',...args],{cwd:project,env,stdio:['ignore',fd,fd]});
  fs.closeSync(fd);children.push(child);return child;
}
async function ready(url,child){
 for(let i=0;i<90;i++){if(child.exitCode!==null)throw Error('local service exited '+child.exitCode);
  try{const response=await fetch(url);if(response.ok)return}catch{}
  await new Promise(r=>setTimeout(r,500));
 }
 throw Error('local service did not become ready '+url);
}
(async()=>{
 fs.mkdirSync(qa,{recursive:true});let browser;
 try{
  const api=launch(['python','../demo-server.py'],'demo-api.log');
  await ready('http://127.0.0.1:18765/health',api);
  const health=await (await fetch('http://127.0.0.1:18765/health')).json();
  assert(health.database_ready&&health.api_key_configured&&!health.provider_configured,'fixture health, no provider');
  const ui=launch(['streamlit','run','streamlit_app.py','--server.address','127.0.0.1','--server.port','18766','--server.headless','true','--browser.gatherUsageStats','false'],'demo-ui.log');
  await ready('http://127.0.0.1:18766/_stcore/health',ui);
  browser=await chromium.launch({headless:true,executablePath:chromium.executablePath(),args:['--no-sandbox']});
  const page=await browser.newPage({viewport:{width:1280,height:1150}});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:18766');
  await page.getByRole('heading',{name:'Chinook Analytics'}).waitFor({timeout:30000});
  await page.getByLabel('Analytics API key',{exact:true}).fill(key);
  await page.getByRole('button',{name:'Run query'}).click();
  await page.getByTestId('stText').filter({hasText:/174\.24/}).waitFor({timeout:30000});
  await page.getByRole('heading',{name:'Chart',exact:true}).waitFor({timeout:30000});
  await page.getByText('5 rows returned · Maximum 200 rows').waitFor({timeout:30000});
  // Confirm actual API fixture rows, canonical SQL and chart data independently.
  const response=await fetch('http://127.0.0.1:18765/query',{method:'POST',headers:{'X-API-Key':key,'Content-Type':'application/json'},body:JSON.stringify({question:'Which 5 genres made the most revenue in the most recent year in the data, and how does that compare with the year before?'})});
  assert.equal(response.status,200);
  const data=await response.json(),gold=JSON.parse(fs.readFileSync(path.join(project,'evals/gold_results.json'),'utf8')).results.find(r=>r.id==='Q23');
  assert.deepEqual(data.rows,gold.rows);assert.deepEqual(data.columns,gold.columns);assert(data.chart&&data.sql.startsWith('WITH'));
  await page.screenshot({path:path.join(qa,'streamlit-demo.png'),fullPage:true});
  await page.getByLabel('Analytics question',{exact:true}).fill('Who are our best customers?');
  await page.getByRole('button',{name:'Run query'}).click();
  await page.getByText('Clarification needed',{exact:true}).waitFor({timeout:30000});
  await page.getByLabel('Analytics API key',{exact:true}).fill('invalid-demo-key');
  await page.getByRole('button',{name:'Run query'}).click();
  await page.getByText(/Invalid or missing API key/).waitFor({timeout:30000});
  assert.deepEqual(errors,[]);
  console.log('PASS real Streamlit browser: actual loopback HTTP, verified rows and chart, clarification, invalid API key; no provider calls.');
 }finally{if(browser)await browser.close();for(const p of children)p.kill('SIGTERM')}
})().catch(e=>{console.error(e);process.exitCode=1});
