import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
const results=[];
for(const model of ['juvenile-v1.glb','juvenile-v2.glb']){
  for(const viewport of [{name:'desktop',width:1280,height:800},{name:'phone',width:390,height:844}]){
    const page=await browser.newPage({viewport:{width:viewport.width,height:viewport.height},deviceScaleFactor:1});
    page.on('pageerror',e=>results.push({model,viewport:viewport.name,pageError:String(e)}));
    await page.goto('http://127.0.0.1:4173/?model='+model,{waitUntil:'networkidle'});
    await page.waitForTimeout(800);
    const ready=await page.evaluate(()=>({loaded:!!window.__qa?.loaded,errors:window.__qa?.errors||[]}));
    if(!ready.loaded){results.push({model,viewport:viewport.name,ready});await page.close();continue;}
    for(const view of ['front','threequarter','side','back']){
      await page.evaluate(v=>window.__qa.setView(v),view);
      await page.waitForTimeout(120);
      const metrics=await page.evaluate(()=>window.__qa.snapshot());
      const file=path.join('../browser',model.replace('.glb','')+'-'+viewport.name+'-'+view+'.png');
      await page.screenshot({path:file});
      results.push({model,viewport:viewport.name,...metrics,screenshot:file});
    }
    await page.close();
  }
}
await browser.close();
fs.writeFileSync('../browser/browser-qa.json',JSON.stringify(results,null,2));
const failures=results.filter(x=>x.pageError||x.ready?.loaded===false||x.glError!==0||x.webgl2===false);
console.log(JSON.stringify({captures:results.length,failures},null,2));
if(failures.length)process.exitCode=1;
