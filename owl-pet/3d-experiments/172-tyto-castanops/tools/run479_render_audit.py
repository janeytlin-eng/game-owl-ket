import bpy,json,hashlib
from pathlib import Path
from mathutils import Vector
ROOT=Path("qa-out/run479");RAW=ROOT/"triposr-raw.glb";MODEL=ROOT/"triposr-mobile.glb"
if not RAW.exists() or RAW.stat().st_size<1024: raise RuntimeError("Missing TripoSR raw GLB")
raw_sha=hashlib.sha256(RAW.read_bytes()).hexdigest()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(RAW))
meshes=[o for o in bpy.context.scene.objects if o.type=="MESH" and len(o.data.polygons)]
if not meshes: raise RuntimeError("No mesh imported from TripoSR GLB")
raw_triangles=sum(len(o.data.polygons) for o in meshes)
color_layers=[]
for obj in meshes:
 attrs=getattr(obj.data,"color_attributes",None)
 if attrs and len(attrs):
  layer=attrs.active_color.name if attrs.active_color else attrs[0].name
  color_layers.append(layer)
  mat=obj.data.materials[0] if obj.data.materials and obj.data.materials[0] else bpy.data.materials.new("Run479_VertexColor_PBR")
  mat.use_nodes=True
  nodes=mat.node_tree.nodes;links=mat.node_tree.links
  bsdf=nodes.get("Principled BSDF")
  if bsdf is None: raise RuntimeError("Principled BSDF missing")
  for link in list(links):
   if link.to_node==bsdf and link.to_socket==bsdf.inputs["Base Color"]: links.remove(link)
  vc=nodes.new("ShaderNodeVertexColor");vc.layer_name=layer
  links.new(vc.outputs["Color"],bsdf.inputs["Base Color"])
  bsdf.inputs["Roughness"].default_value=.92
  obj.data.materials.clear();obj.data.materials.append(mat)
 for poly in obj.data.polygons: poly.use_smooth=True
target=45000;ratio=min(1.0,target/max(raw_triangles,1)*.96)
if ratio<1.0:
 for obj in meshes:
  mod=obj.modifiers.new("Run479_Mobile_Decimate","DECIMATE");mod.ratio=ratio
  bpy.context.view_layer.objects.active=obj;obj.select_set(True)
  bpy.ops.object.modifier_apply(modifier=mod.name);obj.select_set(False)
mobile_triangles=sum(len(o.data.polygons) for o in meshes)
if mobile_triangles>50000: raise RuntimeError(f"Mobile triangle budget exceeded: {mobile_triangles}")
bpy.ops.export_scene.gltf(filepath=str(MODEL),export_format="GLB",export_apply=True,export_materials="EXPORT",export_texcoords=True,export_normals=True,export_colors=True,export_image_format="AUTO")
if not MODEL.exists() or MODEL.stat().st_size<1024: raise RuntimeError("Mobile GLB export failed")
pts=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
lo=Vector(tuple(min(p[i] for p in pts) for i in range(3)));hi=Vector(tuple(max(p[i] for p in pts) for i in range(3)))
dims=hi-lo;center=(lo+hi)*.5;size=max(dims);scene=bpy.context.scene
report={"raw_bytes":RAW.stat().st_size,"raw_sha256":raw_sha,"raw_triangles":raw_triangles,
 "mobile_bytes":MODEL.stat().st_size,"mobile_sha256":hashlib.sha256(MODEL.read_bytes()).hexdigest(),
 "mobile_triangles":mobile_triangles,"mobile_triangle_budget_50k":mobile_triangles<=50000,
 "decimation_ratio":ratio,"mesh_objects":len(meshes),"vertices":sum(len(o.data.vertices) for o in meshes),
 "vertex_color_layers":color_layers,"materials":sorted({m.name for o in meshes for m in o.data.materials if m}),
 "uv_layers":sum(len(o.data.uv_layers) for o in meshes),"dimensions":[float(v) for v in dims],
 "blender_version":bpy.app.version_string}
scene.render.engine="CYCLES";scene.cycles.samples=16;scene.cycles.use_denoising=False;scene.render.resolution_x=768;scene.render.resolution_y=768
scene.render.image_settings.file_format="PNG";scene.render.film_transparent=False
scene.view_settings.view_transform="Standard";scene.view_settings.look="Medium High Contrast"
world=bpy.data.worlds.new("run479_world");world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(.25,.23,.21,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=.8;scene.world=world
def light(name,off,power,diam,up):
 ld=bpy.data.lights.new(name,"AREA");ld.energy=power;ld.shape="DISK";ld.size=diam*size
 ob=bpy.data.objects.new(name,ld);scene.collection.objects.link(ob)
 ob.location=center+Vector(off)*size;ob.rotation_euler=(center-ob.location).to_track_quat("-Z",up).to_euler()
def render_axis(axis,items,up):
 for o in list(scene.objects):
  if o.type in {"LIGHT","CAMERA"}: bpy.data.objects.remove(o,do_unlink=True)
 light("key_"+axis,(2.3,2.6,3.8),700,2.6,up)
 light("fill_"+axis,(-3,.8,2),320,3,up)
 light("rim_"+axis,(0,2,-3.8),420,2.8,up)
 cd=bpy.data.cameras.new("camera_"+axis);cam=bpy.data.objects.new("camera_"+axis,cd);scene.collection.objects.link(cam)
 scene.camera=cam;cd.type="ORTHO";cd.ortho_scale=max(size*1.55,.1)
 for name,d in items:
  cam.location=center+d*size*3.2;cam.rotation_euler=(center-cam.location).to_track_quat("-Z",up).to_euler()
  scene.render.filepath=str(ROOT/(axis+"_"+name+".png"))
  bpy.ops.render.render(write_still=True);print("RENDERED",axis,name,flush=True)
y=[("front",Vector((0,0,1))),("quarter",Vector((1,0,1)).normalized()),("side",Vector((1,0,0))),("back",Vector((0,0,-1)))]
z=[("front",Vector((0,-1,0))),("quarter",Vector((1,-1,0)).normalized()),("side",Vector((1,0,0))),("back",Vector((0,1,0)))]
render_axis("yup",y,"Y");render_axis("zup",z,"Z")
report["axis_hypotheses"]={"y_up":[f"yup_{n}.png" for n,_ in y],"z_up":[f"zup_{n}.png" for n,_ in z]}
(ROOT/"blender-render-audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
sp=ROOT/"status.json"
if sp.exists():
 st=json.loads(sp.read_text(encoding="utf-8"))
 st["mobile_optimized_glb"]={"name":MODEL.name,"bytes":MODEL.stat().st_size,"sha256":report["mobile_sha256"],"triangles":mobile_triangles}
 st["status"]="RAW_TRIPOSR_GLB_AND_MOBILE_DERIVATIVE_EXPORTED"
 sp.write_text(json.dumps(st,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(report,indent=2),flush=True)
