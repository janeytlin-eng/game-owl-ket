import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import { chromium } from 'playwright';

const root=process.cwd();
const run=path.join(root,'qa-out','run473');
const viewer=path.join(root,'qa-out','viewer473');
const pub=path.join(viewer,'public');
fs.mkdirSync(pub,{recursive:true});
for(const name of ['sf3d-v1.glb','sf3d-v2.glb']){
  const src=path.join(run,name);
  if(fs.existsSync(src)) fs.copyFileSync(src,path.join(pub,name));
}
const index=`<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#ece7de}canvas{display:block;width:100%;height:100%}</style><script type="importmap">{"imports":{"three":"./node_modules/three/build/three.module.js","three/addons/":"./node_modules/three/examples/jsm/"}}</script></head><body><script type="module" src="./main.js"></script></body></html>`;
const main=`import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
window.qa={ready:false,errors:[],webgl2:false,triangles:0};
window.addEventListener('error',e=>window.qa.errors.push(String(e.message||e.error||e)));
try{
 const renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:'low-power',preserveDrawingBuffer:true});
 renderer.setPixelRatio(1); renderer.setSize(innerWidth,innerHeight);
 renderer.outputColorSpace=THREE.SRGBColorSpace;
 renderer.toneMapping=THREE.ACESFilmicToneMapping;
 renderer.toneMappingExposure=1.05;
 document.body.appendChild(renderer.domElement);
 const gl=renderer.getContext();
 window.qa.webgl2=gl instanceof WebGL2RenderingContext;
 const scene=new THREE.Scene(); scene.background=new THREE.Color(0xece7de);
 scene.add(new THREE.HemisphereLight(0xfff7e9,0x62574b,2.0));
 const key=new THREE.DirectionalLight(0xffebd4,3.0); key.position.set(3,5,6); scene.add(key);
 const fill=new THREE.DirectionalLight(0xdde7f2,1.0); fill.position.set(-4,2,-3); scene.add(fill);
 const loader=new GLTFLoader();
 const file=new URLSearchParams(location.search).get('model');
 const gltf=await loader.loadAsync('./public/'+file);
 const model=gltf.scene; scene.add(model);
 let triangles=0;
 model.traverse(o=>{if(o.isMesh){const g=o.geometry;triangles+=g.index?g.index.count/3:g.attributes.position.count/3;}});
 const box=new THREE.Box3().setFromObject(model);
 const center=box.getCenter(new THREE.Vector3());
 const size=box.getSize(new THREE.Vector3());
 model.position.sub(center);
 const maxDim=Math.max(size.x,size.y,size.z);
 const camera=new THREE.OrthographicCamera(-1,1,1,-1,0.001,maxDim*30);
 camera.up.set(0,1,0);
 const views={
  front:new THREE.Vector3(0,0,1),
  quarter:new THREE.Vector3(1,0,1).normalize(),
  side:new THREE.Vector3(1,0,0),
  back:new THREE.Vector3(0,0,-1)
 };
 function fit(){
   const aspect=innerWidth/innerHeight;
   const h=maxDim*1.62, w=h*aspect;
   camera.left=-w/2; camera.right=w/2; camera.top=h/2; camera.bottom=-h/2;
   camera.updateProjectionMatrix();
 }
 fit();
 window.addEventListener('resize',()=>{renderer.setSize(innerWidth,innerHeight);fit();});
 window.qa.triangles=triangles;
 window.renderView=async(view)=>{
   const dir=views[view]||views.front;
   camera.position.copy(dir).multiplyScalar(maxDim*3.0);
   camera.lookAt(0,0,0);
   renderer.render(scene,camera);
   await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
   const pixels=new Uint8Array(renderer.domElement.width*renderer.domElement.height*4);
   gl.readPixels(0,0,renderer.domElement.width,renderer.domElement.height,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
   let visible=0,total=0;
   for(let i=0;i<pixels.length;i+=16){
     total++;
     if(Math.abs(pixels[i]-236)>14||Math.abs(pixels[i+1]-231)>14||Math.abs(pixels[i+2]-222)>14) visible++;
   }
   const err=gl.getError();
   return {view,webgl2:window.qa.webgl2,triangles,glError:err,visiblePixelFraction:visible/Math.max(1,total),canvas:[renderer.domElement.width,renderer.domElement.height]};
 };
 renderer.render(scene,camera);
 window.qa.ready=true;
}catch(e){window.qa.errors.push(String(e.stack||e));window.qa.ready=true;}
`;
fs.writeFileSync(path.join(viewer,'index.html'),index);
fs.writeFileSync(path.join(viewer,'main.js'),main);
const mime=(p)=>p.endsWith('.js')?'text/javascript':p.endsWith('.glb')?'model/gltf-binary':p.endsWith('.html')?'text/html':'application/octet-stream';
const server=http.createServer((req,res)=>{
 let u=decodeURIComponent((req.url||'/').split('?')[0]);
 if(u==='/') u='/index.html';
 const f=path.resolve(viewer,'.'+u);
 if(!f.startsWith(path.resolve(viewer))) {res.writeHead(403);return res.end();}
 fs.readFile(f,(err,data)=>{if(err){res.writeHead(404);return res.end(String(err));}res.writeHead(200,{'Content-Type':mime(f),'Access-Control-Allow-Origin':'*'});res.end(data);});
});
await new Promise(resolve=>server.listen(4172,'127.0.0.1',resolve));
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});
const records=[];
try{
 for(const model of ['sf3d-v1.glb','sf3d-v2.glb']){
  if(!fs.existsSync(path.join(pub,model))) continue;
  for(const viewport of [{name:'desktop',width:1280,height:800},{name:'phone',width:390,height:844}]){
   const page=await browser.newPage({viewport:{width:viewport.width,height:viewport.height},deviceScaleFactor:1});
   page.on('pageerror',e=>records.push({model,viewport:viewport.name,pageError:String(e)}));
   await page.goto('http://127.0.0.1:4172/?model='+encodeURIComponent(model),{waitUntil:'networkidle'});
   await page.waitForFunction(()=>window.qa&&window.qa.ready,{timeout:120000});
   const init=await page.evaluate(()=>window.qa);
   for(const view of ['front','quarter','side','back']){
    const metrics=await page.evaluate(v=>window.renderView(v),view);
    const file=path.join(run,`${model.replace('.glb','')}-${viewport.name}-${view}.png`);
    await page.screenshot({path:file});
    records.push({model,viewport:viewport.name,...metrics,errors:init.errors||[],screenshot:path.basename(file)});
   }
   await page.close();
  }
 }
} finally {
 await browser.close();
 await new Promise(resolve=>server.close(resolve));
}
fs.writeFileSync(path.join(run,'browser-qa.json'),JSON.stringify(records,null,2));
console.log(JSON.stringify(records,null,2));
