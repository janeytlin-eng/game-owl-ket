#!/usr/bin/env python3
"""Run478: CPU-only TripoSR MIT image-to-3D reconstruction."""
import os,sys,time,json,math,hashlib,traceback
from pathlib import Path
import numpy as np
from PIL import Image
ROOT=Path("qa-out/run479");ROOT.mkdir(parents=True,exist_ok=True)
SOURCE=Path("owl-pet/3d-experiments/172-tyto-castanops/run471-HUNYUAN-PLUSH-REMESH-GROOM-ART_UNAPPROVED/rightmost_baby_owl_512_rgba.png")
REPO=Path("third_party/TripoSR");RAW=ROOT/"triposr-raw.glb"
EXPECTED="e439928a9ef08d3be266106cb5f2766b6f5a9f2c414d44e8da55ba81732153b8"
status={"run":"479","provider":"open-source TripoSR, local GitHub Actions CPU only",
"source_repo":"https://github.com/VAST-AI-Research/TripoSR","model_repo":"https://huggingface.co/stabilityai/TripoSR",
"license":"MIT for TripoSR code and pretrained model; upstream LICENSE included",
"hardware":"GitHub-hosted CPU runner, no GPU, no paid endpoint, no API token or credits",
"input_sha256":None,"expected_input_sha256":EXPECTED,
"preprocessing":"alpha threshold >204; remove largest opaque near-black rectangular matte component; retain largest foreground component; crop and composite neutral gray RGB 127",
"marching_cubes":"scikit-image CPU patch replacing torchmcubes extension",
"parameters":{"device":"cpu","threads":2,"chunk_size":8192,"marching_cubes_resolution":256,"density_threshold":25.0,"vertex_colors":True},
"status":"STARTED","release":"ART_UNAPPROVED_NO_RELEASE"}
def save_status(): (ROOT/"status.json").write_text(json.dumps(status,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
try:
 if not SOURCE.is_file():raise FileNotFoundError(str(SOURCE))
 if not (REPO/"tsr/system.py").is_file():raise FileNotFoundError("TripoSR source repo missing")
 src=ROOT/"input-original-rgba.png";src.write_bytes(SOURCE.read_bytes());status["input_sha256"]=sha(src)
 if status["input_sha256"]!=EXPECTED:raise RuntimeError("Pinned input SHA mismatch")
 im=Image.open(src).convert("RGBA")
 rgba=np.asarray(im,dtype=np.uint8);alpha=rgba[:,:,3];base=alpha>204
 if int(base.sum())<10000:raise RuntimeError("Foreground alpha mask unexpectedly small")
 # The pinned source contains a large opaque near-black rectangular matte inside its alpha channel.
 # Remove only the largest near-black connected component, retaining small dark eyes/feet/claws.
 from scipy import ndimage
 dark=(rgba[:,:,:3].max(axis=2)<=10)&base
 labels,n_dark=ndimage.label(dark,structure=np.ones((3,3),dtype=np.uint8))
 dark_sizes=np.bincount(labels.ravel());dark_sizes[0]=0
 largest_dark=int(dark_sizes.argmax()) if len(dark_sizes)>1 else 0
 largest_dark_area=int(dark_sizes[largest_dark]) if largest_dark else 0
 dark_ratio=largest_dark_area/max(1,int(base.sum()))
 if not (0.15<=dark_ratio<=0.40):
  raise RuntimeError(f"Expected opaque matte component 15-40% of alpha mask; got {dark_ratio:.4f}")
 base &= labels!=largest_dark
 fg_labels,n_fg=ndimage.label(base,structure=np.ones((3,3),dtype=np.uint8))
 fg_sizes=np.bincount(fg_labels.ravel());fg_sizes[0]=0
 largest_fg=int(fg_sizes.argmax())
 keep=fg_labels==largest_fg
 if int(keep.sum())<50000:raise RuntimeError("Foreground component unexpectedly small after matte removal")
 ys,xs=np.where(keep);bbox=(int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1))
 alpha_clean=np.where(keep,alpha,0).astype(np.uint8)
 rgba_clean=rgba.copy();rgba_clean[:,:,3]=alpha_clean
 Image.fromarray(alpha_clean).save(ROOT/"input-clean-mask.png")
 cleaned=Image.fromarray(rgba_clean);cleaned.save(ROOT/"input-cleaned-rgba.png")
 subject=cleaned.crop(bbox);w,h=subject.size;side=int(math.ceil(max(w,h)/0.85))
 canvas=Image.new("RGBA",(side,side),(127,127,127,255));canvas.alpha_composite(subject,((side-w)//2,(side-h)//2))
 prepared=canvas.resize((512,512),Image.Resampling.LANCZOS).convert("RGB")
 inp=ROOT/"input-triposr-gray.png";prepared.save(inp,optimize=True);status["preprocessed_sha256"]=sha(inp)
 status["segmentation"]={"original_alpha_pixels":int((alpha>204).sum()),"largest_near_black_component_pixels":largest_dark_area,"largest_near_black_component_fraction":round(dark_ratio,6),"foreground_pixels_after_cleanup":int(keep.sum()),"foreground_bbox_xyxy":bbox,"foreground_components_before_keep":int(n_fg),"method":"remove largest opaque RGB<=10 component only after 15-40% area sanity gate; retain largest remaining alpha component; preserve antialiased source alpha"}
 iso=REPO/"tsr/models/isosurface.py";text=iso.read_text(encoding="utf-8")
 old="from torchmcubes import marching_cubes"
 patch="""from skimage import measure
def marching_cubes(level, threshold=0.0):
    volume = level.detach().cpu().numpy().astype(np.float32)
    verts, faces, _, _ = measure.marching_cubes(volume, level=threshold, allow_degenerate=False)
    return torch.from_numpy(verts.astype(np.float32)), torch.from_numpy(faces.astype(np.int64))
"""
 if old in text:iso.write_text(text.replace(old,patch),encoding="utf-8");status["marching_cubes_patch"]="APPLIED"
 elif "def marching_cubes(level, threshold=0.0):" in text:status["marching_cubes_patch"]="ALREADY_PRESENT"
 else:raise RuntimeError("Unexpected TripoSR isosurface.py; safe CPU patch not applicable")
 sys.path.insert(0,str(REPO.resolve()))
 import torch
 torch.set_num_threads(2);torch.set_num_interop_threads(1);torch.set_grad_enabled(False)
 from huggingface_hub import hf_hub_download
 t=time.monotonic();config_path=hf_hub_download(repo_id="stabilityai/TripoSR",filename="config.yaml")
 weights_path=hf_hub_download(repo_id="stabilityai/TripoSR",filename="model.ckpt")
 status["model_files"]={"config_bytes":Path(config_path).stat().st_size,"weights_bytes":Path(weights_path).stat().st_size,"weights_sha256":sha(weights_path)}
 status["model_download_seconds"]=round(time.monotonic()-t,2);save_status()
 from tsr.system import TSR
 t=time.monotonic();model=TSR.from_pretrained("stabilityai/TripoSR",config_name="config.yaml",weight_name="model.ckpt")
 model.renderer.set_chunk_size(8192);model.to("cpu");model.eval()
 status["model_load_seconds"]=round(time.monotonic()-t,2);save_status()
 t=time.monotonic()
 with torch.no_grad():scene_codes=model([prepared],device="cpu")
 status["inference_seconds"]=round(time.monotonic()-t,2);save_status()
 t=time.monotonic()
 with torch.no_grad():meshes=model.extract_mesh(scene_codes,True,resolution=256,threshold=25.0)
 if not meshes or len(meshes[0].faces)==0:raise RuntimeError("TripoSR returned an empty mesh")
 mesh=meshes[0];mesh.export(RAW)
 vc=getattr(mesh.visual,"vertex_colors",None)
 status["mesh_extract_seconds"]=round(time.monotonic()-t,2)
 status["raw_glb"]={"name":RAW.name,"bytes":RAW.stat().st_size,"sha256":sha(RAW),"vertices":len(mesh.vertices),
 "triangles":len(mesh.faces),"watertight":bool(mesh.is_watertight),"winding_consistent":bool(mesh.is_winding_consistent),
 "vertex_color_count":0 if vc is None else len(vc),"bounds":mesh.bounds.tolist()}
 status["status"]="GENERATION_SUCCEEDED"
except Exception as e:
 status["status"]="GENERATION_FAILED";status["error_type"]=type(e).__name__;status["error"]=str(e)[:6000]
 status["traceback"]=traceback.format_exc();(ROOT/"failure-traceback.txt").write_text(status["traceback"],encoding="utf-8");print(status["traceback"],flush=True)
finally:save_status()
print(json.dumps(status,ensure_ascii=False,indent=2,default=str),flush=True)

if status.get("status")!="GENERATION_SUCCEEDED": sys.exit(1)
