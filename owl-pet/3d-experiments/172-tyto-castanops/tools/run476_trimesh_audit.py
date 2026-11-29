#!/usr/bin/env python3
import json, hashlib, traceback
from pathlib import Path
import numpy as np
import trimesh

root=Path("qa-out/run476")
p=root/"hunyuan21-textured-mobile.glb"
report={"file":p.name,"bytes":p.stat().st_size if p.exists() else 0}
try:
    scene=trimesh.load(p,force="scene",process=False)
    geometries=[g for g in scene.geometry.values() if isinstance(g,trimesh.Trimesh)]
    mesh=scene.dump(concatenate=True)
    areas=mesh.area_faces
    components=mesh.split(only_watertight=False)
    materials=[]
    uv_counts=[]
    texture_count=0
    for g in geometries:
        visual=getattr(g,"visual",None)
        uv=getattr(visual,"uv",None)
        uv_counts.append(0 if uv is None else int(len(uv)))
        mat=getattr(visual,"material",None)
        if mat is not None:
            materials.append(getattr(mat,"name",None) or type(mat).__name__)
            for attr in ("baseColorTexture","metallicRoughnessTexture","normalTexture","occlusionTexture","emissiveTexture"):
                if getattr(mat,attr,None) is not None: texture_count+=1
    report.update({
      "sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
      "geometry_objects":len(geometries),
      "vertices":int(len(mesh.vertices)),
      "triangles":int(len(mesh.faces)),
      "is_watertight":bool(mesh.is_watertight),
      "is_winding_consistent":bool(mesh.is_winding_consistent),
      "connected_components":len(components),
      "largest_component_triangles":max((len(c.faces) for c in components),default=0),
      "degenerate_faces":int(np.count_nonzero(areas<1e-12)),
      "face_area_min":float(areas.min()) if len(areas) else None,
      "face_area_median":float(np.median(areas)) if len(areas) else None,
      "face_area_max":float(areas.max()) if len(areas) else None,
      "materials":materials,
      "uv_vertex_counts":uv_counts,
      "pbr_texture_slots_detected":texture_count,
      "bounds":mesh.bounds.tolist(),
      "mobile_triangle_budget_50k":bool(len(mesh.faces)<=50000)
    })
except Exception as exc:
    report["audit_error"]=repr(exc)
    report["traceback"]=traceback.format_exc()
(root/"trimesh-audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print(json.dumps(report,indent=2),flush=True)
