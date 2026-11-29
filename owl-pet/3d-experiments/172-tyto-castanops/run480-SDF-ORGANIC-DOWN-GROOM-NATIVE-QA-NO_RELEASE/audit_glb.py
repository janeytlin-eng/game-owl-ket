#!/usr/bin/env python3
import json, os, sys, hashlib
from pathlib import Path
import trimesh

out = Path(sys.argv[1])
glb = out / "tyto-castanops-juvenile-run480.glb"
if not glb.exists() or glb.stat().st_size < 10000:
    raise SystemExit("GLB missing or implausibly small")
scene = trimesh.load(glb, force="scene", process=False)
geoms = list(scene.geometry.values())
if not geoms:
    raise SystemExit("GLB has no mesh geometry")
triangles = sum(len(g.faces) for g in geoms if hasattr(g, "faces"))
vertices = sum(len(g.vertices) for g in geoms if hasattr(g, "vertices"))
bounds = scene.bounds.tolist()
vertex_color_meshes = 0
uv_meshes = 0
watertight_meshes = 0
material_names = []
for g in geoms:
    visual = getattr(g, "visual", None)
    if visual is not None:
        if getattr(visual, "kind", None) == "vertex":
            vertex_color_meshes += 1
        if getattr(visual, "kind", None) == "texture" and getattr(visual, "uv", None) is not None:
            uv_meshes += 1
    if getattr(g, "is_watertight", False):
        watertight_meshes += 1
    mat = getattr(visual, "material", None) if visual is not None else None
    if mat is not None:
        material_names.append(getattr(mat, "name", None) or "unnamed")
sha = hashlib.sha256(glb.read_bytes()).hexdigest()
result = {
    "file": glb.name,
    "bytes": glb.stat().st_size,
    "sha256": sha,
    "geometry_objects": len(geoms),
    "vertices_total": int(vertices),
    "triangles_total": int(triangles),
    "bounds": bounds,
    "vertex_color_meshes": vertex_color_meshes,
    "uv_meshes": uv_meshes,
    "watertight_geometry_objects": watertight_meshes,
    "materials": sorted(set(material_names)),
    "mobile_triangle_budget_50000": triangles <= 50000,
    "mobile_file_budget_8MiB": glb.stat().st_size <= 8 * 1024 * 1024,
    "release": "ART_UNAPPROVED_NO_RELEASE"
}
(out / "glb-audit.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
if triangles > 50000 or glb.stat().st_size > 8 * 1024 * 1024:
    raise SystemExit("mobile budget failed")
if vertex_color_meshes == 0:
    raise SystemExit("no vertex-colour geometry survived GLB export")
