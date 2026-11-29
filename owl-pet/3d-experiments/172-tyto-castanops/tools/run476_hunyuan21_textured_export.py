#!/usr/bin/env python3
"""Run476: Hunyuan3D-2.1 full generation + textured/simplified GLB export.

Run466 used shape_generation only. The public Space schema also exposes
/generation_all (shape + texture) and /on_export_click (GLB export with
texture and face-count reduction). This run tests that complete free ZeroGPU
path once, anonymously, without paid fallback.
"""
from __future__ import annotations
import hashlib, json, shutil, traceback, time, urllib.request
from pathlib import Path
from PIL import Image
from gradio_client import Client, handle_file

ROOT=Path("qa-out/run476")
ROOT.mkdir(parents=True,exist_ok=True)
SOURCE=Path("owl-pet/3d-experiments/172-tyto-castanops/run471-HUNYUAN-PLUSH-REMESH-GROOM-ART_UNAPPROVED/rightmost_baby_owl_512_rgba.png")
RGBA=ROOT/"input-original-rgba.png"
MATTE=ROOT/"input-neutral-matte.png"
EXPECTED="e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8"
shutil.copy2(SOURCE,RGBA)
im=Image.open(RGBA).convert("RGBA")
if im.size!=(512,512): raise RuntimeError("Expected 512x512 source crop, got "+repr(im.size))
bg=Image.new("RGBA",im.size,(190,184,174,255))
bg.alpha_composite(im)
bg.convert("RGB").save(MATTE,quality=95)
input_sha=hashlib.sha256(RGBA.read_bytes()).hexdigest()
matte_sha=hashlib.sha256(MATTE.read_bytes()).hexdigest()
status={
 "run":"476",
 "provider":"public Hugging Face ZeroGPU Space tencent/Hunyuan3D-2.1",
 "hardware":"anonymous public ZeroGPU; no token, account, paid endpoint or credits",
 "license":"Tencent Hunyuan 3D 2.1 Community License; territory and distribution conditions require review before release",
 "input_sha256":input_sha,
 "expected_input_sha256":EXPECTED,
 "matte_sha256":matte_sha,
 "preprocess":"RGBA alpha composited onto neutral warm gray (190,184,174), matching the proven Run466 input preparation",
 "method":"generation_all (shape + texture) followed by on_export_click (GLB, texture included, simplified mesh)",
 "parameters":{
   "steps":30,"guidance_scale":5.0,"seed":476,"octree_resolution":256,
   "check_box_rembg":True,"num_chunks":8000,"randomize_seed":False,
   "multi_view_inputs":"all None; single front image only",
   "file_type":"glb","reduce_face":True,"export_texture":True,"target_face_num":20000
 },
 "variants":[],
 "status":"STARTED",
 "release":"ART_UNAPPROVED_NO_RELEASE"
}
def save_status(): (ROOT/"status.json").write_text(json.dumps(status,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
def path_of(obj):
    if isinstance(obj,str): return obj
    if isinstance(obj,dict):
        for k in ("path","url","value"):
            v=obj.get(k)
            if isinstance(v,str) and v: return v
    for k in ("path","url","value"):
        v=getattr(obj,k,None)
        if isinstance(v,str) and v: return v
    return None
def copy_file(obj,dst):
    candidate=path_of(obj)
    if not candidate: raise RuntimeError("File output has no path/url: "+repr(obj)[:2000])
    if candidate.startswith(("https://","http://")):
        with urllib.request.urlopen(candidate,timeout=180) as response: data=response.read()
        if len(data)<1024: raise RuntimeError("Remote file too small: "+candidate)
        dst.write_bytes(data)
        return candidate
    p=Path(candidate)
    if not p.is_file(): raise RuntimeError("Returned local file is missing: "+candidate)
    shutil.copy2(p,dst)
    return str(p)
def find_file_refs(obj):
    candidates=[]
    def walk(x):
        if isinstance(x,str):
            if x.startswith(("https://","http://","/")) or Path(x).is_file():
                candidates.append(x)
        elif isinstance(x,dict):
            for k in ("path","url","value"):
                v=x.get(k)
                if isinstance(v,str) and (v.startswith(("https://","http://","/")) or Path(v).is_file()):
                    candidates.append(v)
            for v in x.values(): walk(v)
        elif isinstance(x,(list,tuple)):
            for v in x: walk(v)
        else:
            for k in ("path","url","value"):
                v=getattr(x,k,None)
                if isinstance(v,str): walk(v)
    walk(obj)
    return list(dict.fromkeys(candidates))
def copy_glb(obj,dst):
    candidates=find_file_refs(obj)
    errors=[]
    for c in candidates:
        try:
            if c.startswith(("https://","http://")):
                with urllib.request.urlopen(c,timeout=180) as response: data=response.read()
            else:
                p=Path(c)
                if not p.is_file(): continue
                data=p.read_bytes()
            if len(data)>1024 and data[:4]==b"glTF":
                dst.write_bytes(data)
                return c
        except Exception as e: errors.append(c+": "+repr(e))
    raise RuntimeError("No valid GLB found. file_refs="+repr(candidates)+" errors="+repr(errors)+" output="+repr(obj)[:5000])

save_status()
try:
    if input_sha!=EXPECTED: raise RuntimeError("Pinned RGBA input SHA-256 mismatch")
    client=Client("tencent/Hunyuan3D-2.1",verbose=True,max_workers=1)
    api=client.view_api(return_format="dict")
    (ROOT/"public-gradio-api.json").write_text(json.dumps(api,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
    named=api.get("named_endpoints",{}) if isinstance(api,dict) else {}
    if "/generation_all" not in named or "/on_export_click" not in named:
        raise RuntimeError("Full generation/export endpoints not available: "+repr(list(named)))
    started=time.time()
    args=[
      handle_file(str(MATTE)),
      None,None,None,None,
      30,5.0,476,256,True,8000,False
    ]
    job=client.submit(*args,api_name="/generation_all")
    generated=job.result(timeout=1200)
    (ROOT/"generation-all-result.json").write_text(json.dumps(generated,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
    if not isinstance(generated,(list,tuple)) or len(generated)<2:
        raise RuntimeError("Unexpected /generation_all result: "+repr(generated)[:4000])
    file1=generated[0]; file2=generated[1]
    p1=path_of(file1); p2=path_of(file2)
    status["generation_elapsed_seconds"]=round(time.time()-started,2)
    status["generation_file_outputs"]=[repr(file1)[:1500],repr(file2)[:1500]]
    # Preserve both intermediate files for audit, irrespective of their extension.
    if p1:
        suffix=Path(p1.split("?")[0]).suffix or ".bin"
        copy_file(file1,ROOT/("generation-output-1"+suffix))
    if p2:
        suffix=Path(p2.split("?")[0]).suffix or ".bin"
        copy_file(file2,ROOT/("generation-output-2"+suffix))
    status["mesh_stats"]=generated[3] if len(generated)>3 else None
    status["generation_status"]="GENERATION_ALL_COMPLETED"
    save_status()

    if not p1 or not p2:
        raise RuntimeError("generation_all did not return two usable file paths for the export callback")
    export_started=time.time()
    export_job=client.submit(
      handle_file(p1),handle_file(p2),"glb",True,True,20000,
      api_name="/on_export_click"
    )
    exported=export_job.result(timeout=900)
    (ROOT/"export-result.json").write_text(json.dumps(exported,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
    out=ROOT/"hunyuan21-textured-mobile.glb"
    source_path=copy_glb(exported,out)
    data=out.read_bytes()
    if data[:4]!=b"glTF": raise RuntimeError("Exported file failed GLB magic check")
    status["export_elapsed_seconds"]=round(time.time()-export_started,2)
    status["variants"].append({
      "name":"hunyuan21-textured-mobile",
      "source_path":source_path,
      "bytes":len(data),
      "sha256":hashlib.sha256(data).hexdigest(),
      "status":"GLB_RETRIEVED"
    })
    status["status"]="GENERATION_AND_TEXTURE_EXPORT_SUCCEEDED"
except Exception as exc:
    status["status"]="GENERATION_OR_EXPORT_FAILED"
    status["error_type"]=type(exc).__name__
    status["error"]=str(exc)[:6000]
    status["traceback"]=traceback.format_exc()
    (ROOT/"failure-traceback.txt").write_text(status["traceback"],encoding="utf-8")
    print(status["traceback"],flush=True)
finally:
    save_status()
print(json.dumps(status,ensure_ascii=False,indent=2,default=str),flush=True)
