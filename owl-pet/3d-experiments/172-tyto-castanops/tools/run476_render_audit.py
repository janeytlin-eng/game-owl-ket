import bpy, json, hashlib
from pathlib import Path
from mathutils import Vector

ROOT=Path("qa-out/run476")
ROOT.mkdir(parents=True,exist_ok=True)
MODEL=ROOT/"hunyuan21-textured-mobile.glb"
if not MODEL.exists() or MODEL.stat().st_size<1024:
    raise RuntimeError("Missing textured mobile GLB")
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(MODEL))
meshes=[o for o in bpy.context.scene.objects if o.type=="MESH" and len(o.data.polygons)]
if not meshes: raise RuntimeError("No mesh imported from textured GLB")
points=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
lo=Vector(tuple(min(p[i] for p in points) for i in range(3)))
hi=Vector(tuple(max(p[i] for p in points) for i in range(3)))
dims=hi-lo; center=(lo+hi)*0.5; size=max(dims)
triangles=sum(len(o.data.polygons) for o in meshes)
vertices=sum(len(o.data.vertices) for o in meshes)
materials=sorted({m.name for o in meshes for m in o.data.materials if m})
uv_layers=sum(len(o.data.uv_layers) for o in meshes)
images=sorted({im.name for im in bpy.data.images if im.source=="FILE"})
report={"bytes":MODEL.stat().st_size,"sha256":hashlib.sha256(MODEL.read_bytes()).hexdigest(),
        "mesh_objects":len(meshes),"vertices":vertices,"triangles":triangles,
        "materials":materials,"uv_layers":uv_layers,"embedded_file_images":images,
        "bounds_min":[float(v) for v in lo],"bounds_max":[float(v) for v in hi],
        "dimensions":[float(v) for v in dims]}
scene=bpy.context.scene
scene.render.engine="CYCLES"; scene.cycles.samples=24; scene.cycles.use_denoising=False
scene.render.resolution_x=768; scene.render.resolution_y=768; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"; scene.render.film_transparent=False
scene.view_settings.view_transform="Standard"; scene.view_settings.look="Medium High Contrast"
world=bpy.data.worlds.new("run476_world"); world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.22,0.21,0.19,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=0.8
scene.world=world
def area(name,offset,power,light_size,up):
    ld=bpy.data.lights.new(name,"AREA"); ld.energy=power; ld.shape="DISK"; ld.size=light_size*size
    ob=bpy.data.objects.new(name,ld); scene.collection.objects.link(ob); ob.location=center+Vector(offset)*size
    ob.rotation_euler=(center-ob.location).to_track_quat("-Z",up).to_euler()
def render_axis(axis,views,up):
    # Clear only prior lights/cameras; preserve the imported model.
    for o in list(scene.objects):
        if o.type in {"LIGHT","CAMERA"}: bpy.data.objects.remove(o,do_unlink=True)
    area("key_"+axis,(2.3,2.6,3.8),700,2.6,up)
    area("fill_"+axis,(-3.0,0.8,2.0),320,3.0,up)
    area("rim_"+axis,(0.0,2.0,-3.8),420,2.8,up)
    cd=bpy.data.cameras.new("camera_"+axis); cam=bpy.data.objects.new("camera_"+axis,cd)
    scene.collection.objects.link(cam); scene.camera=cam; cd.type="ORTHO"; cd.ortho_scale=max(size*1.55,0.1)
    for name,direction in views:
        cam.location=center+direction*size*3.2
        cam.rotation_euler=(center-cam.location).to_track_quat("-Z",up).to_euler()
        scene.render.filepath=str(ROOT/(axis+"_"+name+".png"))
        bpy.ops.render.render(write_still=True)
        print("RENDERED",axis,name,flush=True)
# Render both hypotheses; the WebGL Y-up viewer remains the mobile-facing authority.
y_views=[("front",Vector((0,0,1))),("quarter",Vector((1,0,1)).normalized()),("side",Vector((1,0,0))),("back",Vector((0,0,-1)))]
z_views=[("front",Vector((0,-1,0))),("quarter",Vector((1,-1,0)).normalized()),("side",Vector((1,0,0))),("back",Vector((0,1,0)))]
render_axis("yup",y_views,"Y")
render_axis("zup",z_views,"Z")
report["axis_hypotheses"]={"y_up":[f"yup_{n}.png" for n,_ in y_views],"z_up":[f"zup_{n}.png" for n,_ in z_views]}
(ROOT/"blender-render-audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print(json.dumps(report,indent=2),flush=True)
