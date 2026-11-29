#!/usr/bin/env python3
"""Run477: MIT-licensed TRELLIS.2 public ZeroGPU image-to-3D + PBR GLB export."""
from __future__ import annotations
import hashlib,json,shutil,time,traceback
from pathlib import Path
from PIL import Image
from gradio_client import Client,handle_file
import numpy as np

ROOT=Path("qa-out/run477"); ROOT.mkdir(parents=True,exist_ok=True)
SOURCE=Path("owl-pet/3d-experiments/172-tyto-castanops/run471-HUNYUAN-PLUSH-REMESH-GROOM-ART_UNAPPROVED/rightmost_baby_owl_512_rgba.png")
RGBA=ROOT/"input-original-rgba.png"; PREP=ROOT/"input-trellis2-preprocessed.png"
EXPECTED="e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8"
shutil.copy2(SOURCE,RGBA)
raw_sha=hashlib.sha256(RGBA.read_bytes()).hexdigest()
if raw_sha!=EXPECTED: raise RuntimeError("Pinned input SHA mismatch: "+raw_sha)
im=Image.open(RGBA).convert("RGBA")
if im.size!=(512,512): raise RuntimeError("Expected 512x512 input, got "+repr(im.size))
bbox=im.getchannel("A").point(lambda x:255 if x>204 else 0).getbbox()
if not bbox: raise RuntimeError("No foreground alpha")
x0,y0,x1,y1=bbox; cx=(x0+x1)/2; cy=(y0+y1)/2; side=max(x1-x0,y1-y0)
crop=im.crop((int(cx-side//2),int(cy-side//2),int(cx+side//2),int(cy+side//2)))
arr=np.asarray(crop).astype(np.float32)/255.0
rgb=np.clip(arr[:,:,:3]*arr[:,:,3:4],0,1)
Image.fromarray((rgb*255).astype("uint8"),"RGB").save(PREP,optimize=True)
prep_sha=hashlib.sha256(PREP.read_bytes()).hexdigest()
status={"run":"477","provider":"official public Hugging Face Space microsoft/TRELLIS.2",
"hardware":"public ZeroGPU; no paid endpoint, token, account or credits","model_license":"MIT; dependency licenses remain separate",
"input_sha256":raw_sha,"expected_input_sha256":EXPECTED,"preprocessed_sha256":prep_sha,
"preprocessing":"alpha threshold >204, square crop, RGB premultiplied by alpha on black to match official Space",
"method":"image_to_3d then extract_glb in the same Gradio client session",
"parameters":{"seed":477,"resolution":"512","sparse_structure":[7.5,0.7,12,5.0],
"shape_slat":[7.5,0.5,12,3.0],"texture_slat":[1.0,0.0,12,3.0],
"decimation_target":30000,"texture_size":2048},"variants":[],"status":"STARTED","release":"ART_UNAPPROVED_NO_RELEASE"}
def save_status(): (ROOT/"status.json").write_text(json.dumps(status,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
def brief(x,d=0):
 if d>5:return repr(x)[:300]
 if isinstance(x,dict):return {str(k):brief(v,d+1) for k,v in list(x.items())[:40]}
 if isinstance(x,(list,tuple)):return [brief(v,d+1) for v in x[:12]]
 if hasattr(x,"shape") and hasattr(x,"dtype"):return {"type":"array","shape":list(x.shape),"dtype":str(x.dtype)}
 if isinstance(x,str):return x[:1200]
 if isinstance(x,(int,float,bool)) or x is None:return x
 return repr(x)[:1200]
def wait_job(job,label,limit):
 start=time.monotonic(); last=0
 while not job.done():
  elapsed=time.monotonic()-start
  if elapsed-last>=15:
   try: print(label,"ELAPSED",round(elapsed),"STATUS",repr(job.status()),flush=True)
   except Exception as e: print(label,"STATUS_READ_ERROR",repr(e),flush=True)
   last=elapsed
  if elapsed>limit: raise TimeoutError(label+" exceeded "+str(limit)+" seconds")
  time.sleep(3)
 return job.result()
def paths(obj):
 out=[]
 def walk(x):
  if isinstance(x,str):
   if x.startswith(("http://","https://")) or Path(x).is_file():out.append(x)
  elif isinstance(x,dict):
   for k in ("path","url","value","name"):
    v=x.get(k)
    if isinstance(v,str) and (v.startswith(("http://","https://","/")) or Path(v).is_file()):out.append(v)
   for v in x.values():walk(v)
  elif isinstance(x,(list,tuple)):
   for v in x:walk(v)
  else:
   for k in ("path","url","value"):
    v=getattr(x,k,None)
    if isinstance(v,str):walk(v)
 walk(obj);return list(dict.fromkeys(out))
def save_previews(items):
 saved=[]
 for i,item in enumerate(items if isinstance(items,(list,tuple)) else [items]):
  if isinstance(item,Image.Image):
   p=ROOT/f"trellis2-preview-{i:02d}.png";item.save(p);saved.append(p.name);continue
  for c in paths(item):
   if c.startswith(("http://","https://")):continue
   p=Path(c)
   if p.is_file() and p.suffix.lower() in {".png",".jpg",".jpeg",".webp"}:
    dst=ROOT/f"trellis2-preview-{i:02d}{p.suffix.lower()}"
    if p.resolve()!=dst.resolve():shutil.copy2(p,dst)
    saved.append(dst.name);break
 return saved
def copy_glb(obj,dst):
 import urllib.request
 errors=[]
 for c in paths(obj):
  try:
   if c.startswith(("http://","https://")):
    with urllib.request.urlopen(c,timeout=180) as r:data=r.read()
   else:
    p=Path(c)
    if not p.is_file():continue
    data=p.read_bytes()
   if len(data)>1024 and data[:4]==b"glTF":dst.write_bytes(data);return c
  except Exception as e:errors.append(repr(e))
 raise RuntimeError("No GLB found; candidates="+repr(paths(obj))+" errors="+repr(errors))
save_status()
try:
 client=Client("microsoft/TRELLIS.2",verbose=True,max_workers=1)
 api=client.view_api(return_format="dict")
 (ROOT/"public-gradio-api.json").write_text(json.dumps(api,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
 named=api.get("named_endpoints",{}) if isinstance(api,dict) else {}
 status["named_endpoints"]=list(named)
 if "/image_to_3d" not in named or "/extract_glb" not in named:raise RuntimeError("Missing expected endpoints; got "+repr(list(named)))
 args=[handle_file(str(PREP)),477,"512",7.5,0.7,12,5.0,7.5,0.5,12,3.0,1.0,0.0,12,3.0]
 t=time.monotonic(); generated=wait_job(client.submit(*args,api_name="/image_to_3d"),"TRELLIS2_IMAGE_TO_3D",1800)
 status["generation_elapsed_seconds"]=round(time.monotonic()-t,2)
 (ROOT/"generation-result-summary.json").write_text(json.dumps(brief(generated),ensure_ascii=False,indent=2),encoding="utf-8")
 if not isinstance(generated,(list,tuple)) or len(generated)<2:raise RuntimeError("Unexpected generation result "+repr(brief(generated)))
 state=generated[0];status["generation_state_summary"]=brief(state);status["preview_files"]=save_previews(generated[1]);status["generation_status"]="IMAGE_TO_3D_COMPLETED";save_status()
 t=time.monotonic(); exported=wait_job(client.submit(state,30000,2048,api_name="/extract_glb"),"TRELLIS2_EXTRACT_GLB",900)
 (ROOT/"export-result-summary.json").write_text(json.dumps(brief(exported),ensure_ascii=False,indent=2),encoding="utf-8")
 target=ROOT/"trellis2-textured-mobile.glb";source=copy_glb(exported,target);data=target.read_bytes()
 status["export_elapsed_seconds"]=round(time.monotonic()-t,2)
 status["variants"].append({"name":target.name,"source_path":source,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest(),"status":"GLB_RETRIEVED"})
 status["status"]="GENERATION_AND_PBR_GLB_EXPORT_SUCCEEDED"
except Exception as exc:
 status["status"]="GENERATION_OR_EXPORT_FAILED";status["error_type"]=type(exc).__name__;status["error"]=str(exc)[:6000];status["traceback"]=traceback.format_exc()
 (ROOT/"failure-traceback.txt").write_text(status["traceback"],encoding="utf-8");print(status["traceback"],flush=True)
finally:save_status()
print(json.dumps(status,ensure_ascii=False,indent=2,default=str),flush=True)
