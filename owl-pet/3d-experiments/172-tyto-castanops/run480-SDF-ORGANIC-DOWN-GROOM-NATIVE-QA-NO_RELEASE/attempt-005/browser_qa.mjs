import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';

const out = process.env.RUN_OUT || process.cwd();
const errors = [];
const results = [];
const browser = await chromium.launch({
  headless: true,
  args: ['--use-gl=swiftshader','--enable-webgl','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']
});
for (const [label, viewport] of [
  ['phone',{width:390,height:844}],
  ['desktop',{width:1280,height:800}]
]) {
  const page = await browser.newPage({viewport, deviceScaleFactor:1});
  page.on('pageerror', e => errors.push(label + ': ' + String(e)));
  page.on('console', msg => { if (msg.type()==='error') errors.push(label + ': ' + msg.text()); });
  await page.goto('http://127.0.0.1:8765/viewer.html',{waitUntil:'networkidle'});
  await page.waitForFunction(()=>window.__qa && (window.__qa.ready || window.__qa.error),{timeout:90000});
  const ready = await page.evaluate(()=>window.__qa.ready);
  if (!ready) throw new Error('GLB failed to load: '+await page.evaluate(()=>window.__qa.error));
  for (const view of ['front','quarter','side','back']) {
    await page.evaluate(v=>window.__qa.setView(v),view);
    await page.waitForTimeout(180);
    const screenshot = path.join(out,label + '-' + view + '.png');
    await page.screenshot({path:screenshot,fullPage:false});
    const info = await page.evaluate(()=>window.__qa.info());
    results.push({viewport:label,view,...info,screenshot:path.basename(screenshot)});
    if (!info.webgl2 || info.glError!==0) throw new Error(label+'/'+view+' WebGL2 check failed: '+JSON.stringify(info));
  }
  await page.mouse.move(Math.round(viewport.width*0.5),Math.round(viewport.height*0.5));
  await page.mouse.down();
  await page.mouse.move(Math.round(viewport.width*0.62),Math.round(viewport.height*0.5),{steps:5});
  await page.mouse.up();
  await page.waitForTimeout(250);
  const orbitInfo=await page.evaluate(()=>window.__qa.info());
  results.push({viewport:label,interaction:'drag-orbit',...orbitInfo});
  if (!orbitInfo.webgl2 || orbitInfo.glError!==0) throw new Error(label+' drag orbit WebGL2 check failed');
  await page.close();
}
await browser.close();
const report={results,console_errors:errors,all_passed:errors.length===0,renderer:"Chromium SwiftShader software WebGL2; not a physical phone GPU"};
fs.writeFileSync(path.join(out,'browser-qa.json'),JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));
if (!report.all_passed) process.exit(2);
