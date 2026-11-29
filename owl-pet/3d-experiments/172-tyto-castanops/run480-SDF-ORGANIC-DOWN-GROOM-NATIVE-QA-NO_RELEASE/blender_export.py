#!/usr/bin/env python3
"""Import the SDF sculpt, add restrained avian facial/foot anatomy, export GLB and render four views."""
import bpy, math, json, os, sys
from mathutils import Vector, Matrix

# Enable the bundled glTF exporter in headless Blender installations.
try:
    bpy.ops.preferences.addon_enable(module="io_scene_gltf2")
except Exception as addon_error:
    print("glTF add-on enable notice:", repr(addon_error))

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if len(args) < 1:
    raise RuntimeError("usage: blender -b --python blender_export.py -- OUTPUT_DIR")
OUT = os.path.abspath(args[0])
os.makedirs(OUT, exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def make_vertex_material(name, obj, roughness=0.9):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (0.91, 0.87, 0.79, 1.0)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Roughness"].default_value = roughness
    for key in ("Subsurface Weight", "Subsurface"):
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = 0.10
            break
    for key in ("Sheen Weight", "Sheen"):
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = 0.38
            break
    attrs = getattr(obj.data, "color_attributes", None)
    layer_name = attrs[0].name if attrs and len(attrs) else "Col"
    node = nodes.new("ShaderNodeVertexColor")
    node.layer_name = layer_name
    mat.node_tree.links.new(node.outputs["Color"], bsdf.inputs["Base Color"])
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    return mat

def make_material(name, color, roughness=0.6, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat

def import_ply(path, name):
    # Blender 4.0+ uses wm.ply_import; older releases use import_mesh.ply.
    # Track newly created objects instead of trusting selected_objects:
    # the PLY operator can leave the previously imported mesh selected.
    bpy.ops.object.select_all(action="DESELECT")
    try:
        bpy.context.view_layer.objects.active = None
    except Exception:
        pass
    before_names = {obj.name for obj in bpy.data.objects}
    try:
        bpy.ops.wm.ply_import(filepath=path)
    except Exception as modern_error:
        try:
            bpy.ops.import_mesh.ply(filepath=path)
        except Exception as legacy_error:
            raise RuntimeError(
                "PLY import failed with both Blender APIs; "
                f"modern={modern_error!r}; legacy={legacy_error!r}"
            ) from legacy_error
    created = [
        obj for obj in bpy.data.objects
        if obj.name not in before_names and obj.type == "MESH"
    ]
    if not created:
        raise RuntimeError(f"PLY importer created no new mesh object for {path}")
    if len(created) != 1:
        names = [obj.name for obj in created]
        raise RuntimeError(f"Expected one mesh from {path}; created {names}")
    obj = created[0]
    if obj.data.users > 1:
        obj.data = obj.data.copy()
    obj.name = name
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj
def convert_curve_to_mesh(name, points, radii, material, cyclic=False, bevel=0.01, resolution=3):
    curve = bpy.data.curves.new(name + "_curve", type="CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 2
    curve.bevel_depth = bevel
    curve.bevel_resolution = resolution
    spline = curve.splines.new("POLY")
    spline.points.add(len(points)-1)
    for i, (p, radius) in enumerate(zip(points, radii)):
        spline.points[i].co = (p[0], p[1], p[2], 1.0)
        spline.points[i].radius = float(radius)
    spline.use_cyclic_u = cyclic
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.convert(target="MESH")
    obj = bpy.context.object
    obj.name = name
    for poly in obj.data.polygons:
        poly.use_smooth = True
    obj.data.materials.append(material)
    return obj

def add_uv_sphere(name, location, scale, material, segments=32, rings=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, radius=1.0, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for poly in obj.data.polygons:
        poly.use_smooth = True
    obj.data.materials.append(material)
    return obj

def heart_points():
    # Match the exact normalization used by build_model.py so the visible rim
    # follows the integrated SDF heart instead of a hand-estimated outline.
    raw = []
    for i in range(128):
        t = 2.0 * math.pi * i / 128
        x = 16.0 * math.sin(t) ** 3
        y = 13.0 * math.cos(t) - 5.0 * math.cos(2*t) - 2.0 * math.cos(3*t) - math.cos(4*t)
        raw.append((x, y))
    ymin = min(y for _, y in raw)
    ymax = max(y for _, y in raw)
    points = []
    for x, y in raw:
        x = x / 16.0 * 0.36
        y = (y - 0.5 * (ymin + ymax)) / (ymax - ymin) * 0.385 + 0.39
        points.append((x, y, -0.548))
    return points

def add_foot(x, skin_mat, claw_mat, side):
    # Short, partly hidden tarsus and four naturally splayed toes.
    joint = (x, -0.715, -0.015)
    convert_curve_to_mesh("Tarsus_" + side, [(x, -0.585, 0.035), (x, -0.655, 0.015), joint],
                          [0.90, 0.78, 0.60], skin_mat, bevel=0.017, resolution=3)
    toe_paths = [
        [(x, -0.715, -0.015), (x-0.048, -0.755, -0.080), (x-0.086, -0.790, -0.115)],
        [(x, -0.715, -0.015), (x-0.010, -0.775, -0.120), (x-0.014, -0.812, -0.155)],
        [(x, -0.715, -0.015), (x+0.048, -0.755, -0.078), (x+0.086, -0.790, -0.108)],
        [(x, -0.715, 0.000), (x+0.018, -0.750, 0.080), (x+0.020, -0.785, 0.112)]
    ]
    for i, path in enumerate(toe_paths):
        convert_curve_to_mesh("Toe_" + side + "_" + str(i+1), path,
                              [0.78, 0.58, 0.30], skin_mat, bevel=0.012, resolution=3)
        tip = path[-1]
        claw_path = [tip, (tip[0], tip[1]-0.012, tip[2]-0.026)]
        convert_curve_to_mesh("Claw_" + side + "_" + str(i+1), claw_path,
                              [0.8, 0.04], claw_mat, bevel=0.006, resolution=2)

body_path = os.path.join(OUT, "sculpt-body.ply")
down_path = os.path.join(OUT, "soft-down-groom.ply")
body = import_ply(body_path, "Continuous_juvenile_body_heart_disc")
down = import_ply(down_path, "Surface_sampled_soft_down_filaments")
body_mat = make_vertex_material("Cream_white_mesoptile_vertex_PBR", body, 0.92)
down_mat = make_vertex_material("Ivory_soft_down_vertex_PBR", down, 0.95)

# Keep a mobile-safe triangle budget while retaining the separately sampled
# fine groom. The continuous sculpt is simplified first, not the eye/face.
body_faces_before = len(body.data.polygons)
target_body_faces = 17000
if body_faces_before > target_body_faces:
    mod = body.modifiers.new("Mobile_body_LOD", "DECIMATE")
    mod.ratio = target_body_faces / float(body_faces_before)
    bpy.ops.object.select_all(action="DESELECT")
    body.select_set(True)
    bpy.context.view_layer.objects.active = body
    if body.data.users > 1:
        body.data = body.data.copy()
    bpy.ops.object.modifier_apply(modifier=mod.name)

eye_mat = make_material("Deep_walnut_gloss_eyes", (0.025, 0.018, 0.013), 0.12, 0.02)
highlight_mat = make_material("Eye_soft_catchlight", (1.0, 0.94, 0.82), 0.18)
rim_mat = make_material("Soft_warm_buff_heart_disc_edge", (0.60, 0.53, 0.44), 0.88)
beak_mat = make_material("Ivory_horn_beak", (0.80, 0.66, 0.48), 0.42)
skin_mat = make_material("Muted_warm_gray_foot_skin", (0.39, 0.34, 0.29), 0.76)
claw_mat = make_material("Dark_brown_horn_claws", (0.12, 0.075, 0.045), 0.38)

# The heart outline is a shallow feathered rim; the facial volume itself is
# already part of the continuous SDF body.
convert_curve_to_mesh("Integrated_heart_disc_feather_rim", heart_points(),
                      [1.0] * 128, rim_mat, cyclic=True, bevel=0.006, resolution=3)

for side, x in (("L", -0.145), ("R", 0.145)):
    # Smaller, recessed eyes preserve the soft juvenile expression.
    add_uv_sphere("Eye_socket_" + side, (x, 0.455, -0.525), (0.070, 0.076, 0.022), rim_mat)
    add_uv_sphere("Dark_eye_" + side, (x, 0.455, -0.548), (0.052, 0.060, 0.040), eye_mat)
    add_uv_sphere("Eye_catchlight_" + side, (x-0.014, 0.476, -0.582), (0.009, 0.010, 0.004), highlight_mat, 20, 12)
    # Fine lower eyelid arc, deliberately low contrast.
    pts = []
    for i in range(28):
        a = math.pi * (0.08 + 0.84 * i / 27.0)
        pts.append((x + 0.061*math.cos(a), 0.455 - 0.066*math.sin(a), -0.570))
    convert_curve_to_mesh("Lower_eyelid_" + side, pts, [0.45]*len(pts), rim_mat, bevel=0.003, resolution=2)

# Short, softly hooked ivory beak; not an adult-length bill.
convert_curve_to_mesh("Short_ivory_hooked_beak",
                      [(0.0, 0.335, -0.535), (0.0, 0.285, -0.600), (0.0, 0.225, -0.585)],
                      [1.0, 0.58, 0.035], beak_mat, bevel=0.034, resolution=4)

add_foot(-0.22, skin_mat, claw_mat, "L")
add_foot(0.22, skin_mat, claw_mat, "R")

# Scene and lighting.
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else "BLENDER_EEVEE"
scene.render.resolution_x = 640
scene.render.resolution_y = 640
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.render.resolution_percentage = 100
scene.world.color = (0.56, 0.53, 0.48)
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = -0.45
scene.view_settings.gamma = 1.0

def area_light(name, loc, energy, size, color):
    data = bpy.data.lights.new(name, type="AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = (Vector((0.0, 0.0, 0.0)) - obj.location).to_track_quat("-Z", "Y").to_euler()
    return obj

area_light("Large_soft_key", (-3.0, 3.8, -4.0), 250.0, 4.0, (1.0, 0.90, 0.78))
area_light("Cool_fill", (3.5, 1.0, -2.0), 145.0, 3.0, (0.82, 0.88, 1.0))
area_light("Warm_rim", (0.0, 2.5, 3.5), 165.0, 3.0, (1.0, 0.90, 0.78))

def camera_for(name, location):
    data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(cam)
    cam.location = location
    target = Vector((0.0, -0.02, 0.0))
    direction = (target - cam.location).normalized()
    world_up = Vector((0.0, 1.0, 0.0))
    right = direction.cross(world_up)
    if right.length < 1e-6:
        right = Vector((1.0, 0.0, 0.0))
    right.normalize()
    up = right.cross(direction).normalized()
    cam.rotation_euler = Matrix((right, up, -direction)).transposed().to_euler()
    data.type = "ORTHO"
    data.ortho_scale = 2.05
    scene.camera = cam
    return cam

views = {
    "front": (0.0, 0.0, -3.4),
    "quarter": (2.6, 0.0, -2.9),
    "side": (3.5, 0.0, 0.0),
    "back": (0.0, 0.0, 3.4)
}
render_dir = os.path.join(OUT, "renders")
os.makedirs(render_dir, exist_ok=True)
for name, loc in views.items():
    camera_for("Camera_" + name, loc)
    scene.render.filepath = os.path.join(render_dir, name + ".png")
    bpy.ops.render.render(write_still=True)

glb_path = os.path.join(OUT, "tyto-castanops-juvenile-run481.glb")
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(
    filepath=glb_path,
    export_format="GLB",
    export_apply=True,
    export_colors=True,
    export_materials="EXPORT",
    export_yup=False  # model coordinates are already Y-up for the Three.js viewer
)

stats = {
    "run": 481,
    "camera_basis": "explicit world-Y up; corrected side-view roll",
    "blender_version": bpy.app.version_string,
    "body_faces_before_decimate": body_faces_before,
    "body_faces_after_decimate": len(body.data.polygons),
    "down_faces": len(down.data.polygons),
    "scene_mesh_objects": sum(1 for o in scene.objects if o.type == "MESH"),
    "glb_bytes": os.path.getsize(glb_path),
    "glb_path": os.path.basename(glb_path),
    "render_views": sorted(os.listdir(render_dir)),
    "release": "ART_UNAPPROVED_NO_RELEASE"
}
if not os.path.isfile(glb_path) or os.path.getsize(glb_path) < 10000:
    raise RuntimeError("GLB export did not create a valid-sized file")
with open(os.path.join(OUT, "blender-export.json"), "w", encoding="utf-8") as f:
    json.dump(stats, f, indent=2)
print(json.dumps(stats, indent=2))
print("RUN481_BLENDER_EXPORT_OK")
