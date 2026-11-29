import fs from 'node:fs';
import {chromium,devices} from 'playwright';
const output='../browser';fs.mkdirSync(output,{recursive:true});
const browser=await chromium.launch({headless:true,args:['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader','--disable-gpu-sandbox','--enable-webgl','--disable-dev-shm-usage']});
const result={runner:'GitHub Ubuntu Chromium SwiftShader; iPhone-size emulation, not physical phone',checkedAt:new Date().toISOString(),cases:[]};
const views=['+X','-X','+Y','-Y','+Z','-Z','diag+X+Z','diag-X+Z'];
for(const variant of ['variant_085.glb','variant_075.glb']){
  for(const setting of [{name:'desktop',viewport:{width:1280,height:720},mobile:false},{name:'phone390x844',viewport:{width:390,height:844},mobile:true}]){
    const ctx=await browser.newContext(setting.mobile?{viewport:setting.viewport,isMobile:true,hasTouch:true,deviceScaleFactor:2,userAgent:devices['iPhone 13'].userAgent}:{viewport:setting.viewport});
    const page=await ctx.newPage(),errors=[];page.on('pageerror',e=>errors.push(String(e)));page.on('console',m=>{if(m.type()==='error')errors.push(m.text());});
    const one={variant,device:setting.name,views:[]};
    try{
      await page.goto('http://127.0.0.1:4173/?model='+variant,{waitUntil:'networkidle',timeout:60000});
      await page.waitForFunction(()=>window.__qa?.loaded||window.__qa?.errors?.length>0,null,{timeout:60000});await page.waitForTimeout(600);
      for(const view of views){
        await page.evaluate(v=>window.__qa.setView(v),view);await page.waitForTimeout(220);
        const state=await page.evaluate(()=>({loaded:window.__qa.loaded,frames:window.__qa.frames,triangles:window.__qa.triangles,meshCount:window.__qa.meshCount,glError:window.__qa.glError,webglVersion:window.__qa.webglVersion,renderer:window.__qa.renderer,bounds:window.__qa.bounds,camera:window.__qa.camera}));
        const file=variant.replace('.glb','')+'-'+setting.name+'-'+view.replaceAll('+','p').replaceAll('-','m')+'.png';
        await page.screenshot({path:output+'/'+file});one.views.push({view,file,...state});
      }
      const before=await page.evaluate(()=>window.__qa.camera);const x=setting.viewport.width*.35,y=setting.viewport.height*.45;
      await page.mouse.move(x,y);await page.mouse.down();await page.mouse.move(x+setting.viewport.width*.18,y+12,{steps:12});await page.mouse.up();await page.waitForTimeout(300);
      const after=await page.evaluate(()=>window.__qa.camera);one.orbitCameraChanged=JSON.stringify(before)!==JSON.stringify(after);
    }catch(e){one.error=String(e);}
    one.pageErrors=errors;result.cases.push(one);await ctx.close();
  }
}
await browser.close();fs.writeFileSync(output+'/browser_qa.json',JSON.stringify(result,null,2));console.log(JSON.stringify(result,null,2));
const bad=result.cases.some(c=>c.error||c.pageErrors?.length||!c.orbitCameraChanged||c.views?.some(v=>!v.loaded||v.triangles<=0||v.glError!==0||!String(v.webglVersion).includes('WebGL 2')));
if(bad)process.exitCode=2;
