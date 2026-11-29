import bpy, json, math, hashlib
from pathlib import Path
from mathutils import Vector

ROOT=Path("qa-out/run475")
ROOT.mkdir(parents=True,exist_ok=True)
MODEL=ROOT/"sf3d-direct.glb"
if not MODEL.exists() or MODEL.stat().st_size<1024:
    raise RuntimeError("Missing sf3d-direct.glb; render audit must not fabricate output")

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(MODEL))
meshes=[o for o in bpy.context.scene.objects if o.type=="MESH"]
if not meshes:
    raise RuntimeError("GLB imported without mesh objects")

points=[o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
lo=Vector(tuple(min(p[i] for p in points) for i in range(3)))
hi=Vector(tuple(max(p[i] for p in points) for i in range(3)))
dims=hi-lo
center=(lo+hi)*0.5
size=max(dims)
triangles=sum(len(o.data.polygons) for o in meshes)
vertices=sum(len(o.data.vertices) for o in meshes)
materials=sorted({m.name for o in meshes for m in o.data.materials if m})
uv_layers=sum(len(o.data.uv_layers) for o in meshes)
image_names=sorted({im.name for im in bpy.data.images if im.source=="FILE"})

scene=bpy.context.scene
scene.render.engine="CYCLES"
scene.cycles.samples=32
scene.cycles.use_denoising=False
scene.render.resolution_x=768
scene.render.resolution_y=768
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.film_transparent=False
scene.view_settings.view_transform="Standard"
scene.view_settings.look="Medium High Contrast"
scene.view_settings.exposure=0
scene.view_settings.gamma=1
world=bpy.data.worlds.new("run475_world")
world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.22,0.21,0.19,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=0.8
scene.world=world

def area(name,offset,power,light_size):
    data=bpy.data.lights.new(name,"AREA")
    data.energy=power
    data.shape="DISK"
    data.size=light_size*size
    obj=bpy.data.objects.new(name,data)
    scene.collection.objects.link(obj)
    obj.location=center+Vector(offset)*size
    obj.rotation_euler=(center-obj.location).to_track_quat("-Z","Y").to_euler()

area("key",(2.2,2.6,3.8),700,2.4)
area("fill",(-3.0,0.8,2.0),320,3.0)
area("rim",(0.0,2.0,-3.8),420,2.8)

camera_data=bpy.data.cameras.new("run475_camera")
camera=bpy.data.objects.new("run475_camera",camera_data)
scene.collection.objects.link(camera)
scene.camera=camera
camera_data.type="ORTHO"
camera_data.ortho_scale=max(size*1.55,0.1)

# glTF is Y-up. Front is +Z, rear is -Z; all four views share the same axis.
views=[
 ("front",Vector((0,0,1))),
 ("quarter",Vector((1,0,1)).normalized()),
 ("side",Vector((1,0,0))),
 ("back",Vector((0,0,-1)))
]
renders=[]
for name,direction in views:
    camera.location=center+direction*size*3.2
    camera.rotation_euler=(center-camera.location).to_track_quat("-Z","Y").to_euler()
    scene.render.filepath=str(ROOT/("sf3d-direct_"+name+".png"))
    bpy.ops.render.render(write_still=True)
    renders.append("sf3d-direct_"+name+".png")

report={
 "model":"sf3d-direct.glb",
 "bytes":MODEL.stat().st_size,
 "sha256":hashlib.sha256(MODEL.read_bytes()).hexdigest(),
 "mesh_objects":len(meshes),
 "vertices":vertices,
 "triangles":triangles,
 "materials":materials,
 "uv_layers":uv_layers,
 "embedded_file_images":image_names,
 "bounds_min":[float(v) for v in lo],
 "bounds_max":[float(v) for v in hi],
 "dimensions":[float(v) for v in dims],
 "axis_hypothesis":"glTF Y-up; front +Z",
 "renders":renders
}
(ROOT/"blender-render-audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print(json.dumps(report,indent=2),flush=True)
