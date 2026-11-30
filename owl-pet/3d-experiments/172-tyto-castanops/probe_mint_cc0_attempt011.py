#!/usr/bin/env python3
"""Run484 attempt 011: inspect and render a public-domain authored barn-owl GLB as a possible anatomical base."""
import bpy, os, sys, json, hashlib, math
from mathutils import Vector, Matrix

args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
if not args:
    raise RuntimeError("expected output directory")
OUT = os.path.abspath(args[0])
os.makedirs(OUT, exist_ok=True)
SRC = os.path.join(OUT, "mint-barn-owl-cc0.glb")
if not os.path.isfile(SRC) or os.path.getsize(SRC) < 100000:
    raise RuntimeError("CC0 source GLB missing or implausibly small")

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=SRC)
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not meshes:
    raise RuntimeError("GLB importer produced no mesh objects")

coords = []
for obj in meshes:
    for v in obj.data.vertices:
        coords.append(obj.matrix_world @ v.co)
mins = [min(float(v[i]) for v in coords) for i in range(3)]
maxs = [max(float(v[i]) for v in coords) for i in range(3)]
ranges = [maxs[i]-mins[i] for i in range(3)]
center = Vector([(mins[i]+maxs[i])*0.5 for i in range(3)])
vertical_i = max(range(3), key=lambda i:ranges[i])
other = [i for i in range(3) if i != vertical_i]
depth_i = max(other, key=lambda i:ranges[i])
width_i = [i for i in other if i != depth_i][0]
axes = [Vector((1,0,0)), Vector((0,1,0)), Vector((0,0,1))]
vertical, depth_axis, width_axis = axes[vertical_i], axes[depth_i], axes[width_i]
max_dim = max(ranges)
if max_dim <= 0:
    raise RuntimeError("invalid imported bounds")

# Remove imported cameras/lights only; the source mesh and materials are untouched.
for obj in list(bpy.context.scene.objects):
    if obj.type in {"CAMERA","LIGHT"}:
        bpy.data.objects.remove(obj, do_unlink=True)

scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 32
scene.cycles.use_denoising = False
scene.render.threads_mode = "FIXED"
scene.render.threads = 4
scene.render.resolution_x = 640
scene.render.resolution_y = 640
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.view_settings.exposure = -0.35
scene.world.use_nodes = True
world_bg = scene.world.node_tree.nodes.get("Background")
world_bg.inputs["Color"].default_value = (0.72,0.69,0.64,1)
world_bg.inputs["Strength"].default_value = 0.7

def add_area(name, offset, energy, size, color):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = center + offset
    direction = (center - obj.location).normalized()
    right = direction.cross(vertical)
    if right.length < 1e-6:
        right = width_axis.copy()
    right.normalize()
    upv = right.cross(direction).normalized()
    obj.rotation_euler = Matrix((right, upv, -direction)).transposed().to_euler()

add_area("Soft_key", -depth_axis*max_dim*2.5 + vertical*max_dim*2.0 - width_axis*max_dim*1.8, 950, max_dim*2.2, (1.0,0.94,0.86))
add_area("Soft_fill", -depth_axis*max_dim*1.2 + vertical*max_dim*0.4 + width_axis*max_dim*2.0, 620, max_dim*2.0, (0.92,0.95,1.0))
add_area("Rim", depth_axis*max_dim*2.0 + vertical*max_dim*1.5, 700, max_dim*1.8, (1.0,0.91,0.78))

def add_camera(name, direction):
    d = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, d)
    scene.collection.objects.link(cam)
    cam.location = center + direction.normalized()*max_dim*3.8 + vertical*max_dim*0.08
    forward = (center - cam.location).normalized()
    right = forward.cross(vertical)
    if right.length < 1e-6:
        right = width_axis.copy()
    right.normalize()
    upv = right.cross(forward).normalized()
    cam.rotation_euler = Matrix((right, upv, -forward)).transposed().to_euler()
    d.type = "ORTHO"
    d.ortho_scale = max_dim*1.55
    scene.camera = cam

view_dirs = {
    "front": -depth_axis,
    "quarter": (-depth_axis + width_axis*0.72).normalized(),
    "side": width_axis,
    "back": depth_axis
}
render_dir = os.path.join(OUT, "renders")
os.makedirs(render_dir, exist_ok=True)
for view, direction in view_dirs.items():
    add_camera("Camera_"+view, direction)
    scene.render.filepath = os.path.join(render_dir, view+".png")
    bpy.ops.render.render(write_still=True)

def obj_bounds(obj):
    pts = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    return {
        "min":[min(float(p[i]) for p in pts) for i in range(3)],
        "max":[max(float(p[i]) for p in pts) for i in range(3)],
        "dimensions":[max(float(p[i]) for p in pts)-min(float(p[i]) for p in pts) for i in range(3)]
    }

objects = []
triangles = 0
vertices = 0
materials = set()
images = set()
uv_layers = 0
for obj in meshes:
    poly_tri = sum(max(0, len(p.vertices)-2) for p in obj.data.polygons)
    triangles += poly_tri
    vertices += len(obj.data.vertices)
    uv_layers += len(obj.data.uv_layers)
    for mat in obj.data.materials:
        if mat:
            materials.add(mat.name)
            if mat.use_nodes:
                for node in mat.node_tree.nodes:
                    if node.type == "TEX_IMAGE" and node.image:
                        images.add(node.image.name)
    objects.append({
        "name":obj.name,"vertices":len(obj.data.vertices),"polygons":len(obj.data.polygons),
        "triangles":poly_tri,"materials":[m.name if m else None for m in obj.data.materials],
        "uv_layers":[u.name for u in obj.data.uv_layers],"bounds":obj_bounds(obj)
    })

raw = open(SRC,"rb").read()
stats = {
    "run":484,"attempt":11,"state":"ASSET_SCOUT_ONLY_NOT_A_JUVENILE_PET",
    "source_name":"Mint Barn Owl 3D model","source_page":"https://mint.gg/free-3d-models/barn-owl",
    "source_download":"https://cdn.mint.gg/owned-artifacts/84b573359bed07b2dbee22e143ac9fd79a000e2ae4c10d7d88077a5f36902f53",
    "license_claim":"CC0 1.0 Universal per publisher page; retained as source-only until provenance and suitability review",
    "glb_bytes":len(raw),"glb_sha256":hashlib.sha256(raw).hexdigest(),
    "blender_version":bpy.app.version_string,"render_engine":"Cycles CPU",
    "world_bounds":{"min":mins,"max":maxs,"dimensions":ranges},
    "axis_inferred":{"vertical":"XYZ"[vertical_i],"depth":"XYZ"[depth_i],"width":"XYZ"[width_i]},
    "mesh_objects":len(meshes),"vertices_total":vertices,"triangles_total":triangles,
    "materials":sorted(materials),"embedded_images":sorted(images),"uv_layer_count":uv_layers,
    "objects":objects,"render_views":["front","quarter","side","back"],
    "paid_generation":False,"release":"ART_UNAPPROVED_NO_RELEASE"
}
with open(os.path.join(OUT,"asset-probe.json"),"w",encoding="utf-8") as f:
    json.dump(stats,f,indent=2)
print(json.dumps(stats,indent=2))
print("RUN484_ATTEMPT011_ASSET_PROBE_OK")
