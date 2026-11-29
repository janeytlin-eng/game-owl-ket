#!/usr/bin/env python3
import json,sys,hashlib,struct
from pathlib import Path
import numpy as np,trimesh
out=Path(sys.argv[1]); glb=out/"tyto-castanops-juvenile-run483.glb"
if not glb.exists() or glb.stat().st_size<10000: raise SystemExit("GLB missing")
raw=glb.read_bytes(); magic,version,total=struct.unpack_from("<4sII",raw,0)
if magic!=b"glTF" or version!=2 or total!=len(raw): raise SystemExit("invalid GLB header")
n,kind=struct.unpack_from("<I4s",raw,12)
if kind!=b"JSON": raise SystemExit("missing GLB JSON")
doc=json.loads(raw[20:20+n].decode("utf-8").rstrip(" \x00 "))
prims=[p for m in doc.get("meshes",[]) for p in m.get("primitives",[])]
has_color=any("COLOR_0" in p.get("attributes",{}) for p in prims)
has_uv=any("TEXCOORD_0" in p.get("attributes",{}) for p in prims)
mats=doc.get("materials",[])
has_tex=any("baseColorTexture" in m.get("pbrMetallicRoughness",{}) for m in mats) and bool(doc.get("images")) and bool(doc.get("textures"))
scene=trimesh.load(glb,force="scene",process=False); geoms=list(scene.geometry.items())
if not geoms: raise SystemExit("no GLB meshes")
tri=sum(len(g.faces) for _,g in geoms if hasattr(g,"faces")); verts=sum(len(g.vertices) for _,g in geoms if hasattr(g,"vertices"))
body_name,body=next(((n,g) for n,g in geoms if "continuous-body" in n.lower()),(None,None))
if body is None: body_name,body=max(((n,g) for n,g in geoms if hasattr(g,"faces")),key=lambda q:len(q[1].faces))
components=len(body.split(only_watertight=False))
deg=sum(int(np.count_nonzero(g.area_faces<=1e-12)) for _,g in geoms if hasattr(g,"area_faces"))
bad=sum(int(np.size(g.vertices)-np.count_nonzero(np.isfinite(g.vertices))) for _,g in geoms if hasattr(g,"vertices"))
r={"file":glb.name,"bytes":glb.stat().st_size,"sha256":hashlib.sha256(raw).hexdigest(),"geometry_objects":len(geoms),
"vertices_total":int(verts),"triangles_total":int(tri),"body_mesh":body_name,"body_watertight":bool(body.is_watertight),
"body_connected_components":int(components),"degenerate_faces":deg,"nonfinite_vertices":bad,"gltf_color_attributes":has_color,
"gltf_uv_attributes":has_uv,"gltf_base_color_texture":has_tex,"gltf_images":len(doc.get("images",[])),
"valid_PBR_payload":bool(has_color or (has_uv and has_tex)),"mobile_triangle_budget_50000":tri<=50000,
"mobile_file_budget_8MiB":glb.stat().st_size<=8*1024*1024,"release":"ART_UNAPPROVED_NO_RELEASE"}
(out/"glb-audit.json").write_text(json.dumps(r,indent=2)); print(json.dumps(r,indent=2))
if tri>50000 or glb.stat().st_size>8*1024*1024: raise SystemExit("mobile budget failed")
if not r["valid_PBR_payload"]: raise SystemExit("no glTF vertex colour or UV PBR texture payload")
if not body.is_watertight or components!=1: raise SystemExit("body is not one watertight component")
if deg or bad: raise SystemExit("degenerate faces or nonfinite vertices")
