#!/usr/bin/env python3
"""Run466: free public Hunyuan3D-2.1 ZeroGPU shape-only probe for #172.

Research-only. No token, paid endpoint, credits, or fallback is used.
A valid GLB is not an art pass. The single front reference cannot verify back anatomy.
"""
import argparse, hashlib, json, pathlib, shutil, struct, sys, time, traceback
from datetime import datetime, timezone

def sha256(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()

def write_json(path, value):
    pathlib.Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2, default=str))

def walk_glb_values(value):
    if isinstance(value, (str, pathlib.Path)):
        s = str(value)
        if s.lower().split("?")[0].endswith(".glb"):
            yield s
    elif isinstance(value, dict):
        for key, child in value.items():
            if key == "path" and isinstance(child, str) and child.lower().split("?")[0].endswith(".glb"):
                yield child
            else:
                yield from walk_glb_values(child)
    elif isinstance(value, (list, tuple)):
        for child in value:
            yield from walk_glb_values(child)
    elif hasattr(value, "path"):
        yield from walk_glb_values(getattr(value, "path"))

def generate(args):
    from PIL import Image
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    src = pathlib.Path(args.source)
    rgba = Image.open(src).convert("RGBA")
    if rgba.size != (512, 512):
        raise RuntimeError(f"Expected pinned 512x512 crop, got {rgba.size}")
    matte = Image.new("RGBA", rgba.size, (190, 184, 174, 255))
    matte.alpha_composite(rgba)
    matte_path = out / "input-neutral-matte.png"
    matte.convert("RGB").save(matte_path, quality=95)
    shutil.copyfile(src, out / "input-original-rgba.png")
    status = {
        "run": "466",
        "date_utc": datetime.now(timezone.utc).isoformat(),
        "gate": "ART_UNAPPROVED",
        "provider": "https://huggingface.co/spaces/tencent/Hunyuan3D-2.1",
        "model": "Tencent Hunyuan3D-2.1",
        "execution": "public Hugging Face ZeroGPU; anonymous Gradio; shape-only",
        "license": "Tencent Hunyuan 3D 2.1 Community License; research evaluation only; territory and distribution conditions apply",
        "no_paid_fallback": True,
        "no_token_or_account": True,
        "input_path": str(src),
        "input_size": list(rgba.size),
        "input_sha256": sha256(src),
        "matte_sha256": sha256(matte_path),
        "preprocess": "preserve alpha silhouette, composite over neutral warm gray RGB, then use provider native background removal",
        "parameters": {
            "steps": 30, "guidance_scale": 5.0, "seed": 172,
            "octree_resolution": 256, "check_box_rembg": True,
            "num_chunks": 8000, "randomize_seed": False,
            "api_name": "/shape_generation"
        },
        "outcome": "NOT_ATTEMPTED"
    }
    write_json(out / "preflight.json", status)
    try:
        from gradio_client import Client, handle_file
        client = Client("tencent/Hunyuan3D-2.1", verbose=True)
        schema = client.view_api(return_format="dict")
        write_json(out / "public_gradio_api_schema.json", schema)
        status["public_api_connected"] = True
        started = time.monotonic()
        result = client.predict(
            image=handle_file(str(matte_path)),
            steps=30,
            guidance_scale=5.0,
            seed=172,
            octree_resolution=256,
            check_box_rembg=True,
            num_chunks=8000,
            randomize_seed=False,
            api_name="/shape_generation"
        )
        status["elapsed_seconds"] = round(time.monotonic() - started, 2)
        status["result_summary"] = str(result)[:5000]
        paths = list(walk_glb_values(result))
        copied = False
        for candidate in paths:
            if candidate.startswith(("http://", "https://")):
                import requests
                response = requests.get(candidate, timeout=180)
                response.raise_for_status()
                data = response.content
                if len(data) > 20000 and data[:4] == b"glTF":
                    dst = out / "run466_hunyuan21_source_ART_UNAPPROVED.glb"
                    dst.write_bytes(data)
                    copied = True
                    break
            else:
                p = pathlib.Path(candidate)
                if p.is_file() and p.stat().st_size > 20000:
                    dst = out / "run466_hunyuan21_source_ART_UNAPPROVED.glb"
                    shutil.copyfile(p, dst)
                    copied = True
                    break
        if not copied:
            raise RuntimeError("ZeroGPU returned no locally readable GLB; candidates=" + repr(paths)[:1500])
        b = dst.read_bytes()
        if b[:4] != b"glTF" or struct.unpack_from("<I", b, 8)[0] != len(b):
            dst.unlink(missing_ok=True)
            raise RuntimeError("Returned file failed binary glTF magic/declared-length validation")
        status.update({
            "outcome": "TRUE_GLB_GENERATED_UNAPPROVED",
            "glb": dst.name,
            "glb_bytes": len(b),
            "glb_sha256": sha256(dst)
        })
    except Exception as exc:
        status.update({
            "outcome": "FREE_ZEROGPU_BLOCKED_OR_FAILED_NO_MODEL",
            "error_type": type(exc).__name__,
            "error_message": str(exc)[:5000]
        })
        (out / "failure_traceback.txt").write_text(traceback.format_exc())
        print("RUN466_GENERATION_FAILURE", type(exc).__name__, str(exc)[:1000], flush=True)
    finally:
        write_json(out / "run466_status.json", status)
        print("RUN466_STATUS", json.dumps(status, ensure_ascii=False, default=str)[:7000], flush=True)

def render(args):
    import bpy
    from mathutils import Vector
    from math import radians, sin, cos
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    model = pathlib.Path(args.model)
    if not model.is_file():
        raise RuntimeError(f"Missing source GLB: {model}")
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    bpy.ops.import_scene.gltf(filepath=str(model))
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and len(o.data.polygons)]
    if not meshes:
        raise RuntimeError("No mesh after Blender import")
    bounds = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
    lo = Vector((min(v[i] for v in bounds) for i in range(3)))
    hi = Vector((max(v[i] for v in bounds) for i in range(3)))
    center = (lo + hi) / 2
    dims = hi - lo
    size = max(dims)
    if size <= 0:
        raise RuntimeError("Degenerate imported mesh")
    # Warm matte clay is a geometry-inspection material, not a final down texture.
    mat = bpy.data.materials.new("RUN466_Warm_Cream_Clay_Geometry_Only")
    mat.diffuse_color = (0.78, 0.72, 0.63, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.78, 0.72, 0.63, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.92
        bsdf.inputs["Metallic"].default_value = 0.0
    for obj in meshes:
        obj.data.materials.clear()
        obj.data.materials.append(mat)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = False
    scene.render.resolution_x = 640
    scene.render.resolution_y = 640
    scene.render.resolution_percentage = 100
    scene.world.color = (0.25, 0.25, 0.25)
    for obj in list(bpy.data.objects):
        if obj.type == "LIGHT":
            bpy.data.objects.remove(obj, do_unlink=True)
    def area(name, xyz, power, scale):
        data = bpy.data.lights.new(name, type="AREA")
        data.energy = power
        data.shape = "DISK"
        data.size = scale
        obj = bpy.data.objects.new(name, data)
        scene.collection.objects.link(obj)
        obj.location = center + Vector(xyz) * size
        obj.rotation_euler = (center - obj.location).to_track_quat("-Z", "Y").to_euler()
    area("large_softbox", (-2.5, -3.0, 3.2), 420, 4.5 * size)
    area("soft_rim", (1.9, 1.8, 2.8), 300, 3.0 * size)
    camera_data = bpy.data.cameras.new("RUN466_Orthographic_Multiview")
    camera = bpy.data.objects.new("RUN466_Orthographic_Multiview", camera_data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 1.55 * size
    for name, degrees in [("front", 0), ("quarter", 45), ("side", 90), ("back", 180)]:
        angle = radians(degrees)
        camera.location = center + Vector((4 * sin(angle), -4 * cos(angle), 1.5)) * size
        camera.rotation_euler = (center - camera.location).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = str(out / f"run466_{name}_cycles_ART_UNAPPROVED.png")
        bpy.ops.render.render(write_still=True)
        print("RUN466_CYCLES_RENDERED", name, flush=True)
    roundtrip = out / "run466_hunyuan21_blender_roundtrip_ART_UNAPPROVED.glb"
    bpy.ops.export_scene.gltf(filepath=str(roundtrip), export_format="GLB")
    triangles = sum(len(obj.data.polygons) for obj in meshes)
    vertices = sum(len(obj.data.vertices) for obj in meshes)
    metrics = {
        "blender_version": bpy.app.version_string,
        "mesh_objects": len(meshes),
        "vertices": vertices,
        "triangles": triangles,
        "bounds_min": list(lo),
        "bounds_max": list(hi),
        "dimensions": list(dims),
        "roundtrip_bytes": roundtrip.stat().st_size,
        "roundtrip_sha256": sha256(roundtrip),
        "rendered_views": ["front", "quarter", "side", "back"],
        "material_note": "uniform warm matte clay used only to inspect shape; no final fur or PBR texture"
    }
    write_json(out / "run466_blender_metrics.json", metrics)
    print("RUN466_BLENDER_METRICS", json.dumps(metrics), flush=True)

def contact(args):
    from PIL import Image, ImageDraw
    out = pathlib.Path(args.out)
    names = ["front", "quarter", "side", "back"]
    paths = [out / f"run466_{n}_cycles_ART_UNAPPROVED.png" for n in names]
    if not all(p.is_file() for p in paths):
        raise RuntimeError("Missing one or more native Cycles view PNGs")
    sheet = Image.new("RGB", (1280, 1280), (245, 242, 236))
    draw = ImageDraw.Draw(sheet)
    for i, p in enumerate(paths):
        im = Image.open(p).convert("RGB").resize((640, 640))
        x, y = (i % 2) * 640, (i // 2) * 640
        sheet.paste(im, (x, y))
        draw.text((x + 12, y + 10), names[i], fill=(20, 20, 20))
    sheet.save(out / "run466_four_views_ART_UNAPPROVED.jpg", quality=88)
    print("RUN466_CONTACT", out / "run466_four_views_ART_UNAPPROVED.jpg", flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["generate", "render", "contact"], required=True)
    parser.add_argument("--source", default="")
    parser.add_argument("--model", default="")
    parser.add_argument("--out", required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)
    {"generate": generate, "render": render, "contact": contact}[args.mode](args)
