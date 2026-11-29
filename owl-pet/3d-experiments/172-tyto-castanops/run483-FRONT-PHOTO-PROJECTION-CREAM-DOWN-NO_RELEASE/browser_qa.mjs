import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
const out=process.env.RUN_OUT||process.cwd(),errors=[],results=[];
const browser=await chromium.launch({headless:true,args:['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']});
for(const [label,viewport] of [['phone',{width:390,height:844}],['desktop',{width:1280,height:800}]]){
 const page=await browser.newPage({viewport,deviceScaleFactor:1});
 page.on('pageerror',e=>errors.push(label+': pageerror '+String(e)));
 page.on('console',m=>{if(m.type()==='error')errors.push(label+': console '+m.text())});
 page.on('requestfailed',r=>errors.push(label+': request '+r.url()+' '+r.failure()?.errorText));
 await page.goto('http://127.0.0.1:8765/viewer.html',{waitUntil:'domcontentloaded'});
 try{await page.waitForFunction(()=>window.__qa&&(window.__qa.ready||window.__qa.error),null,{timeout:60000})}
 catch(e){
  const diagnostic={status:await page.locator('#status').textContent().catch(()=>null),qa:await page.evaluate(()=>window.__qa||null).catch(()=>null),errors};
  fs.writeFileSync(path.join(out,label+'-startup-diagnostic.json'),JSON.stringify(diagnostic,null,2));
  throw new Error(label+' startup timeout: '+JSON.stringify(diagnostic));
 }
 const ready=await page.evaluate(()=>window.__qa.ready);
 if(!ready)throw new Error(label+' viewer failed: '+await page.evaluate(()=>window.__qa.error));
 for(const view of ['front','quarter','side','back']){
  await page.evaluate(v=>window.__qa.setView(v),view);await page.waitForTimeout(180);
  const shot=path.join(out,label+'-'+view+'.png');await page.screenshot({path:shot});
  const info=await page.evaluate(()=>window.__qa.info());results.push({viewport:label,view,...info,screenshot:path.basename(shot)});
  if(!info.webgl2||info.glError!==0)throw new Error(label+'/'+view+' WebGL2 failed '+JSON.stringify(info));
 }
 await page.mouse.move(viewport.width*.5,viewport.height*.5);await page.mouse.down();
 await page.mouse.move(viewport.width*.63,viewport.height*.5,{steps:5});await page.mouse.up();await page.waitForTimeout(250);
 const info=await page.evaluate(()=>window.__qa.info());results.push({viewport:label,interaction:'drag-orbit',...info});
 if(!info.webgl2||info.glError!==0)throw new Error(label+' drag failed');
 await page.close();
}
await browser.close();
const report={results,console_errors:errors,all_passed:errors.length===0,renderer:'Chromium SwiftShader WebGL2; not a physical phone GPU'};
fs.writeFileSync(path.join(out,'browser-qa.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));
if(!report.all_passed)process.exit(2);
