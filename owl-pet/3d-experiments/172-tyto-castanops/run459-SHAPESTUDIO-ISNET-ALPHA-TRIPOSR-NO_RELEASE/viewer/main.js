import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const modelFile=new URLSearchParams(location.search).get('model')||'variant_085.glb';
window.__qa={loaded:false,frames:0,errors:[],triangles:0,meshCount:0,glError:null,modelFile};
try{
  const renderer=new THREE.WebGLRenderer({antialias:false,alpha:false,powerPreference:'low-power',preserveDrawingBuffer:true});
  renderer.setSize(innerWidth,innerHeight);renderer.setPixelRatio(Math.min(devicePixelRatio,1.5));renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.setClearColor(0x20272e,1);document.body.appendChild(renderer.domElement);
  const gl=renderer.getContext();window.__qa.webglVersion=gl.getParameter(gl.VERSION);window.__qa.renderer=String(gl.getParameter(gl.RENDERER));
  const scene=new THREE.Scene();scene.background=new THREE.Color(0x20272e);scene.add(new THREE.HemisphereLight(0xfff1dd,0x5d6872,2));
  const key=new THREE.DirectionalLight(0xffe9d2,3);key.position.set(3,5,6);scene.add(key);
  const fill=new THREE.DirectionalLight(0xc5d8ee,1.2);fill.position.set(-4,2,-3);scene.add(fill);
  const camera=new THREE.PerspectiveCamera(36,innerWidth/innerHeight,.001,1000);
  const controls=new OrbitControls(camera,renderer.domElement);controls.enableDamping=false;controls.enablePan=false;
  let center=new THREE.Vector3(),distance=3;
  const dirs={"+X":new THREE.Vector3(1,0,0),"-X":new THREE.Vector3(-1,0,0),"+Y":new THREE.Vector3(0,1,0),"-Y":new THREE.Vector3(0,-1,0),"+Z":new THREE.Vector3(0,0,1),"-Z":new THREE.Vector3(0,0,-1),"diag+X+Z":new THREE.Vector3(1,0,1).normalize(),"diag-X+Z":new THREE.Vector3(-1,0,1).normalize()};
  window.__qa.setView=(name)=>{const d=dirs[name];camera.up=(Math.abs(d.y)>.95)?new THREE.Vector3(0,0,1):new THREE.Vector3(0,1,0);camera.position.copy(center).addScaledVector(d,distance);camera.lookAt(center);controls.target.copy(center);controls.update();window.__qa.view=name;};
  new GLTFLoader().load('/'+modelFile,gltf=>{
    const root=gltf.scene;scene.add(root);root.updateMatrixWorld(true);const box=new THREE.Box3().setFromObject(root);if(box.isEmpty())throw new Error('empty bounds');
    center.copy(box.getCenter(new THREE.Vector3()));const size=box.getSize(new THREE.Vector3());
    const tv=Math.tan(THREE.MathUtils.degToRad(camera.fov)*.5),th=tv*(innerWidth/innerHeight);
    distance=Math.max(size.x/(2*th*.72),size.y/(2*tv*.72),size.z/(2*tv*.72))*1.12;
    camera.near=Math.max(.0005,distance*.001);camera.far=Math.max(100,distance*100);camera.updateProjectionMatrix();
    root.traverse(o=>{if(o.isMesh){window.__qa.meshCount++;window.__qa.triangles+=(o.geometry.index?o.geometry.index.count:o.geometry.attributes.position.count)/3;}});
    window.__qa.bounds=size.toArray();window.__qa.loaded=true;window.__qa.setView('+Z');
  },undefined,e=>window.__qa.errors.push(String(e)));
  function frame(){requestAnimationFrame(frame);controls.update();renderer.render(scene,camera);window.__qa.frames++;window.__qa.glError=gl.getError();window.__qa.camera=camera.position.toArray();}
  frame();addEventListener('resize',()=>{camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight);});
}catch(e){window.__qa.errors.push(String(e));}
