import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const root=process.cwd();
const run=path.join(root,'qa-out','run474');
fs.mkdirSync(run,{recursive:true});
const input=path.join(run,'rightmost_baby_owl_512_rgba.png');
fs.copyFileSync(path.join(root,'owl-pet/3d-experiments/172-tyto-castanops/run471-HUNYUAN-PLUSH-REMESH-GROOM-ART_UNAPPROVED/rightmost_baby_owl_512_rgba.png'),input);
const status={run:'474',provider:'Hugging Face public Space stabilityai/stable-fast-3d',access:'browser UI through public ZeroGPU Space; no token or paid endpoint',input:path.basename(input),status:'STARTED',variants:[],release:'ART_UNAPPROVED_NO_RELEASE',events:[]};
const pending=[];
let captured=false;
const output=path.join(run,'sf3d-v1.glb');
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
const page=await browser.newPage({viewport:{width:1440,height:1000},acceptDownloads:true});
page.on('console',m=>status.events.push({type:'console',level:m.type(),text:m.text().slice(0,500)}));
page.on('pageerror',e=>status.events.push({type:'pageerror',text:String(e).slice(0,1000)}));
page.on('requestfailed',r=>status.events.push({type:'requestfailed',url:r.url(),error:r.failure()?.errorText}));
page.on('response',res=>{
  const url=res.url();
  const p=(async()=>{
    try{
      if(!url.includes('gradio_api/file') && !url.toLowerCase().endsWith('.glb')) return;
      const body=await res.body();
      if(body.length>1024 && body.subarray(0,4).toString('ascii')==='glTF'){
        const dest=captured?path.join(run,'sf3d-extra-'+Date.now()+'.glb'):output;
        fs.writeFileSync(dest,body);
        captured=true;
        status.events.push({type:'glb-response',url,bytes:body.length,path:path.basename(dest),contentType:res.headers()['content-type']||null});
      }
    }catch(e){status.events.push({type:'response-body-error',url,error:String(e).slice(0,500)});}
  })();
  pending.push(p);
});
page.on('download',async d=>{
  try{
    const name=d.suggestedFilename();
    const dest=path.join(run,name.toLowerCase().endsWith('.glb')?'sf3d-download.glb':name);
    await d.saveAs(dest);
    if(dest.endsWith('.glb')) captured=true;
    status.events.push({type:'download',name,path:path.basename(dest)});
  }catch(e){status.events.push({type:'download-error',error:String(e)});}
});

try{
  const url='https://stabilityai-stable-fast-3d.hf.space';
  status.url=url;
  await page.goto(url,{waitUntil:'domcontentloaded',timeout:120000});
  await page.waitForTimeout(4000);
  status.title=await page.title();
  status.initialText=(await page.locator('body').innerText()).slice(0,6000);
  await page.screenshot({path:path.join(run,'space-initial.png'),fullPage:true});
  const files=page.locator('input[type="file"]');
  const fileCount=await files.count();
  status.fileInputCount=fileCount;
  if(fileCount<1) throw new Error('No file input found on public Space UI');
  await files.first().setInputFiles(input);
  await page.waitForTimeout(5000);
  await page.screenshot({path:path.join(run,'space-after-upload.png'),fullPage:true});
  const runButton=page.getByRole('button',{name:'Run',exact:true});
  const removeButton=page.getByRole('button',{name:'Remove Background',exact:true});
  if(await removeButton.isVisible().catch(()=>false)){
    status.events.push({type:'remove-background-button-visible'});
    await removeButton.click();
    await runButton.waitFor({state:'visible',timeout:90000});
  }
  await runButton.waitFor({state:'visible',timeout:90000});
  status.events.push({type:'run-button-visible'});
  // Default native topology, 1024 texture. The Space's native UI preserves its
  // hidden Gradio State and button values, avoiding the public API state omission.
  const started=Date.now();
  await runButton.click();
  status.events.push({type:'run-clicked'});
  const deadline=Date.now()+600000;
  while(Date.now()<deadline && !captured){
    await page.waitForTimeout(1000);
    await Promise.allSettled(pending);
    const body=(await page.locator('body').innerText().catch(()=>'' )).slice(0,6000);
    if(body.includes('Error') || body.includes('Traceback')) status.events.push({type:'visible-error-text',text:body.slice(-1500)});
  }
  await Promise.allSettled(pending);
  await page.waitForTimeout(4000);
  status.elapsed_seconds=Math.round((Date.now()-started)/1000);
  status.finalText=(await page.locator('body').innerText()).slice(0,8000);
  status.model3dElements=await page.locator('gradio-litmodel3d, lit-model3d, model-viewer, canvas').count();
  status.downloadLinks=await page.locator('a[download],a[href*="gradio_api/file"]').evaluateAll(as=>as.map(a=>({text:(a.innerText||'').slice(0,100),href:a.href,download:a.download}))).catch(()=>[]);
  await page.screenshot({path:path.join(run,'space-after-run.png'),fullPage:true});
  fs.writeFileSync(path.join(run,'space-after-run.html'),await page.content());
  if(fs.existsSync(output)){
    status.variants.push({name:'sf3d-v1',bytes:fs.statSync(output).size,sha256:(await import('node:crypto')).createHash('sha256').update(fs.readFileSync(output)).digest('hex'),status:'GLB_RETRIEVED'});
    status.status='GENERATION_SUCCEEDED';
  }else{
    const dl=path.join(run,'sf3d-download.glb');
    if(fs.existsSync(dl)){
      fs.copyFileSync(dl,output);
      status.variants.push({name:'sf3d-v1',bytes:fs.statSync(output).size,status:'GLB_RETRIEVED'});
      status.status='GENERATION_SUCCEEDED';
    }else{
      status.status='GENERATION_FAILED';
      status.error='No GLB response/download was captured after the Run button completed or timed out.';
    }
  }
}catch(e){
  status.status='GENERATION_FAILED';
  status.error=String(e.stack||e);
}finally{
  status.events=status.events.slice(-300);
  fs.writeFileSync(path.join(run,'status.json'),JSON.stringify(status,null,2));
  await browser.close();
}
console.log(JSON.stringify(status,null,2));
