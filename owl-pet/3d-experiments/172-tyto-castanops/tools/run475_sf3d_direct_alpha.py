#!/usr/bin/env python3
"""Run475: direct Stable Fast 3D alpha-preserving endpoint probe.

The prior Run472/473/474 paths all entered the failing background-removal
callback. The public Space also exposes /lambda(File)->LitModel3D, which is
the direct reconstruction endpoint. This run calls only that endpoint once.
No token, paid endpoint, or account is used.
"""
from __future__ import annotations
import hashlib, json, shutil, traceback, urllib.request, time
from pathlib import Path
from gradio_client import Client, handle_file

ROOT=Path("qa-out/run475")
ROOT.mkdir(parents=True, exist_ok=True)
SOURCE=Path("owl-pet/3d-experiments/172-tyto-castanops/run471-HUNYUAN-PLUSH-REMESH-GROOM-ART_UNAPPROVED/rightmost_baby_owl_512_rgba.png")
INPUT=ROOT/"rightmost_baby_owl_512_rgba.png"
EXPECTED="e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8"
OUT=ROOT/"sf3d-direct.glb"
shutil.copy2(SOURCE,INPUT)
actual=hashlib.sha256(INPUT.read_bytes()).hexdigest()
status={
  "run":"475",
  "provider":"Hugging Face public Space stabilityai/stable-fast-3d",
  "hardware":"public ZeroGPU; anonymous Gradio client; no token or paid endpoint",
  "model":"stabilityai/stable-fast-3d",
  "method":"direct /lambda File -> LitModel3D endpoint; bypasses the failing /requires_bg_remove and /run_button callbacks",
  "input":str(INPUT),
  "input_sha256":actual,
  "expected_input_sha256":EXPECTED,
  "variants":[],
  "status":"STARTED",
  "release":"ART_UNAPPROVED_NO_RELEASE",
  "license_gate":"Stability AI Community License; verify registration, attribution and entity revenue eligibility before any release"
}
(ROOT/"status.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
def find_paths(obj):
    found=[]
    if isinstance(obj,str):
        if obj.lower().split("?")[0].endswith(".glb"): found.append(obj)
    elif isinstance(obj,dict):
        for v in obj.values(): found.extend(find_paths(v))
    elif isinstance(obj,(list,tuple)):
        for v in obj: found.extend(find_paths(v))
    else:
        for attr in ("path","url","value","name"):
            v=getattr(obj,attr,None)
            if isinstance(v,str) and v.lower().split("?")[0].endswith(".glb"): found.append(v)
    return list(dict.fromkeys(found))
def copy_result(result):
    candidates=find_paths(result)
    errors=[]
    for candidate in candidates:
        try:
            if candidate.startswith(("https://","http://")):
                with urllib.request.urlopen(candidate,timeout=120) as response:
                    data=response.read()
                if len(data)>1024 and data[:4]==b"glTF":
                    OUT.write_bytes(data); return candidate
            else:
                p=Path(candidate)
                if p.is_file() and p.stat().st_size>1024:
                    data=p.read_bytes()
                    if data[:4]==b"glTF":
                        shutil.copy2(p,OUT); return str(p)
        except Exception as exc:
            errors.append(candidate+": "+repr(exc))
    raise RuntimeError("No valid GLB in direct endpoint result; candidates="+repr(candidates)+" errors="+repr(errors)+" result="+repr(result)[:4000])
try:
    if actual!=EXPECTED:
        raise RuntimeError("Pinned reference SHA-256 mismatch; refusing to send changed input")
    client=Client("stabilityai/stable-fast-3d",verbose=True,max_workers=1)
    api=client.view_api(return_format="dict")
    (ROOT/"gradio-api.json").write_text(json.dumps(api,indent=2,default=str),encoding="utf-8")
    named=api.get("named_endpoints",{}) if isinstance(api,dict) else {}
    direct=None
    for name in named:
        if "lambda" in str(name).lower():
            direct=name; break
    if direct is None:
        raise RuntimeError("Direct /lambda endpoint not exposed. Available endpoints: "+repr(list(named)))
    status["direct_endpoint"]=direct
    (ROOT/"status.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
    started=time.time()
    job=client.submit(handle_file(str(INPUT)),api_name=direct)
    result=job.result(timeout=900)
    (ROOT/"direct-result.json").write_text(json.dumps(result,indent=2,default=str),encoding="utf-8")
    source_path=copy_result(result)
    data=OUT.read_bytes()
    if data[:4]!=b"glTF": raise RuntimeError("Captured output does not have GLB magic")
    status["variants"].append({
      "name":"sf3d-direct",
      "source_path":source_path,
      "bytes":len(data),
      "sha256":hashlib.sha256(data).hexdigest(),
      "elapsed_seconds":round(time.time()-started,2),
      "status":"GLB_RETRIEVED"
    })
    status["status"]="GENERATION_SUCCEEDED"
except Exception as exc:
    status["status"]="GENERATION_FAILED"
    status["error"]=repr(exc)
    status["traceback"]=traceback.format_exc()
    print(status["traceback"],flush=True)
finally:
    (ROOT/"status.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
print(json.dumps(status,indent=2),flush=True)
