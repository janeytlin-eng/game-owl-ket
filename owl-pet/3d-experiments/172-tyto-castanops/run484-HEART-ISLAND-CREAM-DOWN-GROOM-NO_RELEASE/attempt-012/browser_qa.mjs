import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
const out=process.cwd(),errors=[],failures=[],results=[];
const assets=[{id:'mint',model:'./mint/mint-barn-owl-cc0.glb'},{id:'vinish',model:'./vinish/barn-owl.glb'}];
const browser=await chromium.launch({headless:true,args:['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']});
for(const [label,viewport] of [['phone',{width:390,height:844}],['desktop',{width:1280,height:800}]]){
  for(const asset of assets){
    const page=await browser.newPage({viewport,deviceScaleFactor:1});
    page.on('pageerror',e=>errors.push(label+'/'+asset.id+': pageerror '+String(e)));
    page.on('console',m=>{if(m.type()==='error')errors.push(label+'/'+asset.id+': console '+m.text())});
    page.on('requestfailed',r=>errors.push(label+'/'+asset.id+': request '+r.url()+' '+r.failure()?.errorText));
    try{
      await page.goto('http://127.0.0.1:8765/viewer.html?model='+encodeURIComponent(asset.model),{waitUntil:'domcontentloaded'});
      await page.waitForFunction(()=>window.__qa&&(window.__qa.ready||window.__qa.error),null,{timeout:60000});
      if(!(await page.evaluate(()=>window.__qa.ready)))throw new Error(await page.evaluate(()=>window.__qa.error));
      for(const view of ['front','quarter','side','back']){
        await page.evaluate(v=>window.__qa.setView(v),view);await page.waitForTimeout(180);
        const shot=path.join(out,label+'-'+asset.id+'-'+view+'.png');await page.screenshot({path:shot});
        const info=await page.evaluate(()=>window.__qa.info());results.push({viewport:label,asset:asset.id,view,...info,screenshot:path.basename(shot)});
        if(!info.webgl2||info.glError!==0)throw new Error(view+' WebGL2 failed '+JSON.stringify(info));
      }
      await page.mouse.move(viewport.width*.5,viewport.height*.5);await page.mouse.down();
      await page.mouse.move(viewport.width*.63,viewport.height*.5,{steps:5});await page.mouse.up();await page.waitForTimeout(250);
      const info=await page.evaluate(()=>window.__qa.info());results.push({viewport:label,asset:asset.id,interaction:'drag-orbit',...info});
      if(!info.webgl2||info.glError!==0)throw new Error('drag WebGL2 failed');
    }catch(e){failures.push({viewport:label,asset:asset.id,error:String(e)});}
    await page.close();
  }
}
await browser.close();
const report={results,failures,console_errors:errors,all_passed:failures.length===0&&errors.length===0,renderer:'Chromium SwiftShader WebGL2; not a physical phone GPU'};
fs.writeFileSync(path.join(out,'browser-qa.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));
if(!report.all_passed)process.exit(2);
