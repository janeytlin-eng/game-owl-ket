#!/usr/bin/env python3
"""Run479: CPU-only TripoSR with corrected foreground mask."""
import os,sys,time,json,math,hashlib,traceback
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT=Path("qa-out/run479");ROOT.mkdir(parents=True,exist_ok=True)
SOURCE=Path("owl-pet/3d-experiments/172-tyto-castanops/run471-HUNYUAN-PLUSH-REMESH-GROOM-ART_UNAPPROVED/rightmost_baby_owl_512_rgba.png")
REPO=Path("third_party/TripoSR");RAW=ROOT/"triposr-raw.glb"
EXPECTED="e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8"
status={
 "run":"479","provider":"open-source TripoSR, local GitHub Actions CPU only",
 "source_repo":"https://github.com/VAST-AI-Research/TripoSR",
 "model_repo":"https://huggingface.co/stabilityai/TripoSR",
 "license":"MIT for TripoSR code and pretrained model; upstream LICENSE included",
 "hardware":"GitHub-hosted CPU runner, no GPU, no paid endpoint, no API token or credits",
 "source_sha256":None,"expected_source_sha256":EXPECTED,
 "preprocessing":"remove edge-connected near-black background components from alpha mask; crop cleaned foreground; composite neutral gray RGB 127",
 "marching_cubes":"scikit-image CPU patch replacing torchmcubes extension",
 "parameters":{"device":"cpu","threads":2,"chunk_size":8192,"marching_cubes_resolution":256,"density_threshold":25.0,"vertex_colors":True},
 "status":"STARTED","release":"ART_UNAPPROVED_NO_RELEASE"
}
def save_status():
 (ROOT/"status.json").write_text(json.dumps(status,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
def sha(p):
 return hashlib.sha256(Path(p).read_bytes()).hexdigest()
try:
 if not SOURCE.is_file(): raise FileNotFoundError(str(SOURCE))
 if not (REPO/"tsr/system.py").is_file(): raise FileNotFoundError("TripoSR source repo missing")
 src=ROOT/"input-original-rgba.png";src.write_bytes(SOURCE.read_bytes())
 status["source_sha256"]=sha(src)
 if status["source_sha256"]!=EXPECTED: raise RuntimeError("Pinned source SHA mismatch")
 rgba=np.array(Image.open(src).convert("RGBA"))
 rgb=rgba[:,:,:3].copy();alpha=rgba[:,:,3].copy()
 # The source alpha matte contains a large opaque black rectangle attached to the
 # image background. Remove only near-black components connected to the image edge;
 # isolated black eyes and small facial details remain separate and are preserved.
 black=(rgb.max(axis=2)<24)
 labels,n=ndimage.label(black)
 edge_labels=np.unique(np.concatenate([labels[0,:],labels[-1,:],labels[:,0],labels[:,-1]]))
 edge_labels=edge_labels[edge_labels>0]
 remove=np.isin(labels,edge_labels)
 removed=int(remove.sum())
 alpha[remove]=0
 clean_rgba=np.dstack([rgb,alpha]).astype(np.uint8)
 clean_path=ROOT/"input-cleaned-alpha.png";Image.fromarray(clean_rgba,"RGBA").save(clean_path,optimize=True)
 mask=Image.fromarray(alpha).point(lambda x:255 if x>10 else 0)
 bbox=mask.getbbox()
 if not bbox: raise RuntimeError("Cleaned foreground alpha is empty")
 subject=Image.fromarray(clean_rgba,"RGBA").crop(bbox)
 w,h=subject.size;side=int(math.ceil(max(w,h)/0.84))
 canvas=Image.new("RGBA",(side,side),(127,127,127,255))
 canvas.alpha_composite(subject,((side-w)//2,(side-h)//2))
 prepared=canvas.resize((512,512),Image.Resampling.LANCZOS).convert("RGB")
 inp=ROOT/"input-triposr-gray.png";prepared.save(inp,optimize=True)
 status["mask_cleanup"]={"algorithm":"edge-connected near-black component removal","threshold_rgb_max_lt":24,
  "edge_connected_components_removed":int(len(edge_labels)),"pixels_removed":removed,"cleaned_bbox":list(bbox),
  "cleaned_input_sha256":sha(clean_path),"preprocessed_sha256":sha(inp)}
 # Guard against the rectangular matte returning: no large edge-connected black region
 # may remain in the RGB input after neutral compositing.
 dark_prepared=(np.asarray(prepared).max(axis=2)<24)
 dark_labels,dark_n=ndimage.label(dark_prepared)
 dark_edge=np.unique(np.concatenate([dark_labels[0,:],dark_labels[-1,:],dark_labels[:,0],dark_labels[:,-1]]))
 if np.any(dark_edge>0):
  raise RuntimeError("Residual edge-connected near-black background remains after matte cleanup")
 iso=REPO/"tsr/models/isosurface.py";text=iso.read_text(encoding="utf-8")
 old="from torchmcubes import marching_cubes"
 patch="""from skimage import measure
def marching_cubes(level, threshold=0.0):
    volume = level.detach().cpu().numpy().astype(np.float32)
    verts, faces, _, _ = measure.marching_cubes(volume, level=threshold, allow_degenerate=False)
    return torch.from_numpy(verts.astype(np.float32)), torch.from_numpy(faces.astype(np.int64))
"""
 if old in text:
  iso.write_text(text.replace(old,patch),encoding="utf-8");status["marching_cubes_patch"]="APPLIED"
 elif "def marching_cubes(level, threshold=0.0):" in text:
  status["marching_cubes_patch"]="ALREADY_PRESENT"
 else: raise RuntimeError("Unexpected TripoSR isosurface.py; safe CPU patch not applicable")
 sys.path.insert(0,str(REPO.resolve()))
 import torch
 torch.set_num_threads(2);torch.set_num_interop_threads(1);torch.set_grad_enabled(False)
 from huggingface_hub import hf_hub_download
 t=time.monotonic()
 config_path=hf_hub_download(repo_id="stabilityai/TripoSR",filename="config.yaml")
 weights_path=hf_hub_download(repo_id="stabilityai/TripoSR",filename="model.ckpt")
 status["model_files"]={"config_bytes":Path(config_path).stat().st_size,"weights_bytes":Path(weights_path).stat().st_size,"weights_sha256":sha(weights_path)}
 status["model_download_seconds"]=round(time.monotonic()-t,2);save_status()
 from tsr.system import TSR
 t=time.monotonic()
 model=TSR.from_pretrained("stabilityai/TripoSR",config_name="config.yaml",weight_name="model.ckpt")
 model.renderer.set_chunk_size(8192);model.to("cpu");model.eval()
 status["model_load_seconds"]=round(time.monotonic()-t,2);save_status()
 t=time.monotonic()
 with torch.no_grad(): scene_codes=model([prepared],device="cpu")
 status["inference_seconds"]=round(time.monotonic()-t,2);save_status()
 t=time.monotonic()
 with torch.no_grad(): meshes=model.extract_mesh(scene_codes,True,resolution=256,threshold=25.0)
 if not meshes or len(meshes[0].faces)==0: raise RuntimeError("TripoSR returned an empty mesh")
 mesh=meshes[0];mesh.export(RAW)
 vc=getattr(mesh.visual,"vertex_colors",None)
 status["mesh_extract_seconds"]=round(time.monotonic()-t,2)
 status["raw_glb"]={"name":RAW.name,"bytes":RAW.stat().st_size,"sha256":sha(RAW),"vertices":len(mesh.vertices),
  "triangles":len(mesh.faces),"watertight":bool(mesh.is_watertight),"winding_consistent":bool(mesh.is_winding_consistent),
  "vertex_color_count":0 if vc is None else len(vc),"bounds":mesh.bounds.tolist()}
 status["status"]="GENERATION_SUCCEEDED"
except Exception as e:
 status["status"]="GENERATION_FAILED";status["error_type"]=type(e).__name__;status["error"]=str(e)[:6000]
 status["traceback"]=traceback.format_exc()
 (ROOT/"failure-traceback.txt").write_text(status["traceback"],encoding="utf-8")
 print(status["traceback"],flush=True)
finally:
 save_status()
print(json.dumps(status,ensure_ascii=False,indent=2,default=str),flush=True)
