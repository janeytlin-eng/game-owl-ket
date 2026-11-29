import fs from 'node:fs';
import {chromium,devices} from 'playwright';
const out='../browser';fs.mkdirSync(out,{recursive:true});
const browser=await chromium.launch({headless:true,args:['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader','--disable-gpu-sandbox','--enable-webgl','--disable-dev-shm-usage']});
const result={runner:'Ubuntu Chromium SwiftShader WebGL2; phone-size emulation only, not physical device',checkedAt:new Date().toISOString(),cases:[]};
for(const model of ['juvenile-v1.glb','juvenile-v2.glb']){
  for(const setting of [{name:'desktop',viewport:{width:1280,height:720},mobile:false},{name:'phone390x844',viewport:{width:390,height:844},mobile:true}]){
    const ctx=await browser.newContext(setting.mobile?{viewport:setting.viewport,isMobile:true,hasTouch:true,deviceScaleFactor:2,userAgent:devices['iPhone 13'].userAgent}:{viewport:setting.viewport});
    const page=await ctx.newPage(),errors=[];page.on('pageerror',e=>errors.push(String(e)));page.on('console',m=>{if(m.type()==='error')errors.push(m.text());});
    const one={model,device:setting.name,views:[]};
    try{
      await page.goto('http://127.0.0.1:4173/?model='+model,{waitUntil:'networkidle',timeout:60000});
      await page.waitForFunction(()=>window.__qa?.loaded||window.__qa?.errors?.length>0,null,{timeout:60000});await page.waitForTimeout(500);
      for(const view of ['front','threequarter','side','back']){
        await page.evaluate(v=>window.__qa.setView(v),view);await page.waitForTimeout(250);
        const state=await page.evaluate(()=>({loaded:window.__qa.loaded,frames:window.__qa.frames,triangles:window.__qa.triangles,meshCount:window.__qa.meshCount,glError:window.__qa.glError,webglVersion:window.__qa.webglVersion,renderer:window.__qa.renderer,bounds:window.__qa.bounds}));
        const file=model.replace('.glb','')+'-'+setting.name+'-'+view+'.png';await page.screenshot({path:out+'/'+file});one.views.push({view,file,...state});
      }
      const before=await page.evaluate(()=>window.__qa.bounds);const x=setting.viewport.width*.35,y=setting.viewport.height*.45;
      await page.mouse.move(x,y);await page.mouse.down();await page.mouse.move(x+setting.viewport.width*.15,y+12,{steps:10});await page.mouse.up();await page.waitForTimeout(250);
      one.orbitTested=true;
    }catch(e){one.error=String(e);}
    one.pageErrors=errors;result.cases.push(one);await ctx.close();
  }
}
await browser.close();fs.writeFileSync(out+'/browser_qa.json',JSON.stringify(result,null,2));console.log(JSON.stringify(result,null,2));
const bad=result.cases.some(c=>c.error||c.pageErrors?.length||c.views?.some(v=>!v.loaded||v.triangles<=0||v.glError!==0||!String(v.webglVersion).includes('WebGL 2')));
if(bad)process.exitCode=2;
