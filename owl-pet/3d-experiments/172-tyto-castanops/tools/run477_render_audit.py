import bpy,json,hashlib
from pathlib import Path
from mathutils import Vector
ROOT=Path("qa-out/run477"); MODEL=ROOT/"trellis2-textured-mobile.glb"
if not MODEL.exists() or MODEL.stat().st_size<1024:raise RuntimeError("Missing TRELLIS.2 GLB")
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(MODEL))
meshes=[o for o in bpy.context.scene.objects if o.type=="MESH" and len(o.data.polygons)]
if not meshes:raise RuntimeError("No mesh imported")
pts=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
lo=Vector(tuple(min(p[i] for p in pts) for i in range(3)));hi=Vector(tuple(max(p[i] for p in pts) for i in range(3)))
dims=hi-lo;center=(lo+hi)*.5;size=max(dims);scene=bpy.context.scene
report={"bytes":MODEL.stat().st_size,"sha256":hashlib.sha256(MODEL.read_bytes()).hexdigest(),"mesh_objects":len(meshes),
"vertices":sum(len(o.data.vertices) for o in meshes),"triangles":sum(len(o.data.polygons) for o in meshes),
"materials":sorted({m.name for o in meshes for m in o.data.materials if m}),"uv_layers":sum(len(o.data.uv_layers) for o in meshes),
"file_images":sorted({im.name for im in bpy.data.images if im.source=="FILE"}),"dimensions":[float(v) for v in dims]}
scene.render.engine="CYCLES";scene.cycles.samples=24;scene.render.resolution_x=768;scene.render.resolution_y=768
scene.render.image_settings.file_format="PNG";scene.view_settings.view_transform="Standard";scene.view_settings.look="Medium High Contrast"
world=bpy.data.worlds.new("run477_world");world.use_nodes=True;world.node_tree.nodes["Background"].inputs["Color"].default_value=(.25,.23,.21,1);world.node_tree.nodes["Background"].inputs["Strength"].default_value=.8;scene.world=world
def light(name,off,power,diam,up):
 ld=bpy.data.lights.new(name,"AREA");ld.energy=power;ld.shape="DISK";ld.size=diam*size
 ob=bpy.data.objects.new(name,ld);scene.collection.objects.link(ob);ob.location=center+Vector(off)*size;ob.rotation_euler=(center-ob.location).to_track_quat("-Z",up).to_euler()
def render_axis(axis,items,up):
 for o in list(scene.objects):
  if o.type in {"LIGHT","CAMERA"}:bpy.data.objects.remove(o,do_unlink=True)
 light("key_"+axis,(2.3,2.6,3.8),700,2.6,up);light("fill_"+axis,(-3,.8,2),320,3,up);light("rim_"+axis,(0,2,-3.8),420,2.8,up)
 cd=bpy.data.cameras.new("camera_"+axis);cam=bpy.data.objects.new("camera_"+axis,cd);scene.collection.objects.link(cam);scene.camera=cam;cd.type="ORTHO";cd.ortho_scale=max(size*1.55,.1)
 for name,d in items:
  cam.location=center+d*size*3.2;cam.rotation_euler=(center-cam.location).to_track_quat("-Z",up).to_euler()
  scene.render.filepath=str(ROOT/(axis+"_"+name+".png"));bpy.ops.render.render(write_still=True);print("RENDERED",axis,name,flush=True)
y=[("front",Vector((0,0,1))),("quarter",Vector((1,0,1)).normalized()),("side",Vector((1,0,0))),("back",Vector((0,0,-1)))]
z=[("front",Vector((0,-1,0))),("quarter",Vector((1,-1,0)).normalized()),("side",Vector((1,0,0))),("back",Vector((0,1,0)))]
render_axis("yup",y,"Y");render_axis("zup",z,"Z")
report["axis_hypotheses"]={"y_up":[f"yup_{n}.png" for n,_ in y],"z_up":[f"zup_{n}.png" for n,_ in z]}
(ROOT/"blender-render-audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8");print(json.dumps(report,indent=2),flush=True)
