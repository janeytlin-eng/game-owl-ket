#!/usr/bin/env python3
"""Run472: free public ZeroGPU Stable Fast 3D UV-textured reconstruction.
No token, paid endpoint, or private credential is used.
"""
from __future__ import annotations
import json, shutil, traceback, hashlib, time, urllib.request
from pathlib import Path
from gradio_client import Client, handle_file

ROOT = Path("qa-out/run473")
ROOT.mkdir(parents=True, exist_ok=True)
SOURCE = Path("owl-pet/3d-experiments/172-tyto-castanops/run471-HUNYUAN-PLUSH-REMESH-GROOM-ART_UNAPPROVED/rightmost_baby_owl_512_rgba.png")
INPUT = ROOT / "rightmost_baby_owl_512_rgba.png"
shutil.copy2(SOURCE, INPUT)
status = {
    "run": "473",
    "provider": "Hugging Face public Space stabilityai/stable-fast-3d",
    "hardware": "public ZeroGPU; anonymous Gradio client; no token",
    "model": "stabilityai/stable-fast-3d",
    "license": "Stability AI Community License; commercial use is permitted subject to registration/attribution and the USD 1M annual revenue threshold; verify entity eligibility before release",
    "input": str(INPUT),
    "input_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
    "variants": [],
    "status": "STARTED",
    "release": "ART_UNAPPROVED_NO_RELEASE"
}
(ROOT / "status.json").write_text(json.dumps(status, indent=2), encoding="utf-8")

def find_paths(obj):
    found=[]
    if isinstance(obj, str):
        if obj.lower().endswith(".glb"):
            found.append(obj)
    elif isinstance(obj, dict):
        for k,v in obj.items():
            if k in {"path","url","value","name"} and isinstance(v,str) and v.lower().endswith(".glb"):
                found.append(v)
            found.extend(find_paths(v))
    elif isinstance(obj,(list,tuple)):
        for v in obj: found.extend(find_paths(v))
    else:
        for attr in ("path","url","value","name"):
            v=getattr(obj,attr,None)
            if isinstance(v,str) and v.lower().endswith(".glb"): found.append(v)
    return list(dict.fromkeys(found))

def copy_glb(result, destination):
    candidates=find_paths(result)
    errors=[]
    for candidate in candidates:
        try:
            p=Path(candidate)
            if p.is_file() and p.stat().st_size>1024:
                shutil.copy2(p,destination)
                return str(p)
            if candidate.startswith(("http://","https://")):
                urllib.request.urlretrieve(candidate,destination)
                if destination.stat().st_size>1024: return candidate
        except Exception as e:
            errors.append(f"{candidate}: {e}")
    raise RuntimeError("No readable GLB found in Gradio result. candidates="+repr(candidates)+" errors="+repr(errors)+" result="+repr(result)[:5000])

def call(client, api, args, label):
    print(f"CALL {label} api={api} args={repr(args)[:1000]}", flush=True)
    job=client.submit(*args, api_name=api)
    result=job.result(timeout=900)
    print(f"RESULT {label}: {repr(result)[:5000]}", flush=True)
    return result

try:
    print("Connecting to public Stable Fast 3D ZeroGPU Space", flush=True)
    client=Client("stabilityai/stable-fast-3d", verbose=True, max_workers=1)
    api=client.view_api(return_format="dict")
    (ROOT/"gradio-api.json").write_text(json.dumps(api,indent=2,default=str),encoding="utf-8")
    named=api.get("named_endpoints",{}) if isinstance(api,dict) else {}
    print("NAMED_ENDPOINTS", list(named.keys()), flush=True)
    if not named:
        print("ENDPOINTS_OBJECT", repr(getattr(client,"endpoints",None))[:10000], flush=True)
    def choose(term):
        for name,spec in named.items():
            if term.lower() in str(name).lower():
                return name
        for name,spec in named.items():
            if term.lower() in json.dumps(spec,default=str).lower():
                return name
        return None
    prep_api=choose("requires_bg_remove")
    run_api=choose("run_button")
    if not prep_api or not run_api:
        raise RuntimeError("Expected Gradio endpoints were not exposed. requires_bg_remove="+repr(prep_api)+" run_button="+repr(run_api))
    uploaded=handle_file(str(INPUT))
    # The input already has an alpha channel. This invokes the Space's native foreground resize
    # path without a second segmentation pass that could damage the eyes or down.
    prep=call(client,prep_api,[uploaded,0.85],"prepare-transparent-input")
    if not isinstance(prep,(list,tuple)) or len(prep)<1:
        raise RuntimeError("Unexpected preprocessing response: "+repr(prep)[:3000])
    # Gradio omits hidden State outputs from the public API schema. The call above
    # nevertheless updates the Space session state; run_button must be called on
    # the same Client session and uses the five public inputs listed by view_api.
    status["preprocess_response"] = repr(prep)[:2000]
    variants=[
        {"name":"sf3d-v1","remesh":"None","vertex_count":-1,"texture_size":2048},
        {"name":"sf3d-v2","remesh":"Triangle","vertex_count":20000,"texture_size":2048}
    ]
    for spec in variants:
        # Refresh the Space's hidden background_state before each variant.
        prep=call(client,prep_api,[uploaded,0.85],"prepare-"+spec["name"])
        started=time.time()
        result=call(client,run_api,[uploaded,0.85,spec["remesh"],spec["vertex_count"],spec["texture_size"]],spec["name"])
        out=ROOT/(spec["name"]+".glb")
        source_path=copy_glb(result,out)
        entry={**spec,"source_path":source_path,"bytes":out.stat().st_size,
               "sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
               "elapsed_seconds":round(time.time()-started,2),"status":"GLB_RETRIEVED"}
        status["variants"].append(entry)
        (ROOT/"status.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
    status["status"]="GENERATION_SUCCEEDED"
except Exception as exc:
    status["status"]="GENERATION_FAILED"
    status["error"]=repr(exc)
    status["traceback"]=traceback.format_exc()
    print(status["traceback"],flush=True)
finally:
    (ROOT/"status.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
print(json.dumps(status,indent=2),flush=True)
