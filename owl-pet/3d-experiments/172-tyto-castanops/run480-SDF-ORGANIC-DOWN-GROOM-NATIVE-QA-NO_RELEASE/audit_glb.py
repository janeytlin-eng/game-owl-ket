#!/usr/bin/env python3
import json, os, sys, hashlib
from pathlib import Path
import numpy as np
import trimesh

out = Path(sys.argv[1])
glb = out / "tyto-castanops-juvenile-run481.glb"
if not glb.exists() or glb.stat().st_size < 10000:
    raise SystemExit("GLB missing or implausibly small")
scene = trimesh.load(glb, force="scene", process=False)
geoms = list(scene.geometry.items())
if not geoms:
    raise SystemExit("GLB has no mesh geometry")

triangles = sum(len(g.faces) for _, g in geoms if hasattr(g, "faces"))
vertices = sum(len(g.vertices) for _, g in geoms if hasattr(g, "vertices"))
bounds = scene.bounds.tolist()
vertex_color_meshes = 0
uv_meshes = 0
pbr_textured_meshes = 0
watertight_geometry_objects = 0
degenerate_faces = 0
nonfinite_vertices = 0
material_names = []
texture_sizes = []

for name, g in geoms:
    if not hasattr(g, "faces") or not hasattr(g, "vertices"):
        continue
    nonfinite_vertices += int(np.size(g.vertices) - np.count_nonzero(np.isfinite(g.vertices)))
    if hasattr(g, "area_faces"):
        degenerate_faces += int(np.count_nonzero(g.area_faces <= 1e-12))
    visual = getattr(g, "visual", None)
    mat = getattr(visual, "material", None) if visual is not None else None
    if visual is not None and getattr(visual, "kind", None) == "vertex":
        vertex_color_meshes += 1
    if visual is not None and getattr(visual, "kind", None) == "texture" and getattr(visual, "uv", None) is not None:
        uv_meshes += 1
        tex = getattr(mat, "baseColorTexture", None) if mat is not None else None
        if tex is None and mat is not None:
            tex = getattr(mat, "image", None)
        if tex is not None:
            try:
                arr = np.asarray(tex)
                if arr.ndim >= 2 and arr.size > 0:
                    pbr_textured_meshes += 1
                    texture_sizes.append([int(arr.shape[1]), int(arr.shape[0])])
            except Exception:
                pass
    if getattr(g, "is_watertight", False):
        watertight_geometry_objects += 1
    if mat is not None:
        material_names.append(getattr(mat, "name", None) or "unnamed")

body_name, body = next(((n, g) for n, g in geoms if "sculpt-body" in n.lower()), (None, None))
body_watertight = bool(body is not None and getattr(body, "is_watertight", False))
body_components = len(body.split(only_watertight=False)) if body is not None else None
sha = hashlib.sha256(glb.read_bytes()).hexdigest()
texture_payload_ok = vertex_color_meshes > 0 or pbr_textured_meshes > 0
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
    "pbr_textured_meshes": pbr_textured_meshes,
    "texture_sizes": texture_sizes,
    "watertight_geometry_objects": watertight_geometry_objects,
    "body_mesh": body_name,
    "body_watertight": body_watertight,
    "body_connected_components": body_components,
    "degenerate_faces": degenerate_faces,
    "nonfinite_vertices": nonfinite_vertices,
    "materials": sorted(set(material_names)),
    "mobile_triangle_budget_50000": triangles <= 50000,
    "mobile_file_budget_8MiB": glb.stat().st_size <= 8 * 1024 * 1024,
    "valid_PBR_payload": texture_payload_ok,
    "release": "ART_UNAPPROVED_NO_RELEASE"
}
(out / "glb-audit.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
if triangles > 50000 or glb.stat().st_size > 8 * 1024 * 1024:
    raise SystemExit("mobile budget failed")
if not texture_payload_ok:
    raise SystemExit("no vertex-colour or UV-mapped PBR texture payload survived GLB export")
if body is None or not body_watertight or body_components != 1:
    raise SystemExit("continuous body mesh is not a single watertight component")
if degenerate_faces or nonfinite_vertices:
    raise SystemExit("degenerate faces or non-finite vertices detected")
