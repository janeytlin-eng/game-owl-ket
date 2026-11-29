#!/usr/bin/env python3
import json,hashlib,traceback
from pathlib import Path
import numpy as np,trimesh
root=Path("qa-out/run479");p=root/"triposr-mobile.glb";r={"file":p.name,"bytes":p.stat().st_size if p.exists() else 0}
try:
 s=trimesh.load(p,force="scene",process=False)
 gs=[g for g in s.geometry.values() if isinstance(g,trimesh.Trimesh)]
 m=s.dump(concatenate=True)
 areas=m.area_faces;comps=m.split(only_watertight=False)
 vc=getattr(m.visual,"vertex_colors",None);uv=getattr(m.visual,"uv",None)
 r.update({"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"geometry_objects":len(gs),
  "vertices":len(m.vertices),"triangles":len(m.faces),"is_watertight":bool(m.is_watertight),
  "is_winding_consistent":bool(m.is_winding_consistent),"connected_components":len(comps),
  "largest_component_triangles":max((len(c.faces) for c in comps),default=0),
  "degenerate_faces":int(np.count_nonzero(areas<1e-12)),
  "vertex_color_count":0 if vc is None else int(len(vc)),
  "uv_vertex_count":0 if uv is None else int(len(uv)),
  "bounds":m.bounds.tolist(),"mobile_triangle_budget_50k":bool(len(m.faces)<=50000)})
except Exception as e:
 r["audit_error"]=repr(e);r["traceback"]=traceback.format_exc()
(root/"trimesh-audit.json").write_text(json.dumps(r,indent=2),encoding="utf-8")
print(json.dumps(r,indent=2),flush=True)
if "audit_error" in r: raise RuntimeError(r["audit_error"])
