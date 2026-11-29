#!/usr/bin/env python3
"""Run482 attempt-002 Blender CPU Cycles export and four-view renders."""
import bpy,math,json,os,sys
from mathutils import Vector,Matrix
args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
if not args: raise RuntimeError("expected output directory")
OUT=os.path.abspath(args[0]); os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
def vmat(name,obj,rough,sheen,sub):
 m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes.get("Principled BSDF"); b.inputs["Roughness"].default_value=rough
 for k in ("Subsurface Weight","Subsurface"):
  if k in b.inputs: b.inputs[k].default_value=sub; break
 for k in ("Sheen Weight","Sheen"):
  if k in b.inputs: b.inputs[k].default_value=sheen; break
 attrs=getattr(obj.data,"color_attributes",None); layer=attrs[0].name if attrs and len(attrs) else "Col"
 n=m.node_tree.nodes.new("ShaderNodeVertexColor"); n.layer_name=layer; m.node_tree.links.new(n.outputs["Color"],b.inputs["Base Color"])
 obj.data.materials.clear(); obj.data.materials.append(m); return m
def mat(name,color,rough):
 m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes.get("Principled BSDF")
 b.inputs["Base Color"].default_value=(*color,1); b.inputs["Roughness"].default_value=rough; return m
def import_ply(path,name):
 bpy.ops.object.select_all(action="DESELECT")
 try: bpy.context.view_layer.objects.active=None
 except: pass
 before={o.name for o in bpy.data.objects}
 try: bpy.ops.wm.ply_import(filepath=path)
 except Exception as e:
  try: bpy.ops.import_mesh.ply(filepath=path)
  except Exception as e2: raise RuntimeError(f"PLY import failed {e!r}/{e2!r}")
 made=[o for o in bpy.data.objects if o.name not in before and o.type=="MESH"]
 if len(made)!=1: raise RuntimeError(f"expected one new mesh; got {[o.name for o in made]}")
 o=made[0]; o.name=name; o.data=o.data.copy()
 for p in o.data.polygons: p.use_smooth=True
 return o
def curve(name,pts,rads,m,bevel,res=3):
 c=bpy.data.curves.new(name+"_curve","CURVE"); c.dimensions="3D"; c.resolution_u=3; c.bevel_depth=bevel; c.bevel_resolution=res
 s=c.splines.new("POLY"); s.points.add(len(pts)-1)
 for i,(p,r) in enumerate(zip(pts,rads)): s.points[i].co=(*p,1); s.points[i].radius=float(r)
 o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o)
 bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active=o
 bpy.ops.object.convert(target="MESH"); o=bpy.context.object; o.name=name
 for p in o.data.polygons: p.use_smooth=True
 o.data.materials.append(m); return o
def sphere(name,loc,scale,m,seg=24,rings=16):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rings,radius=1,location=loc)
 o=bpy.context.object; o.name=name; o.scale=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 for p in o.data.polygons: p.use_smooth=True
 o.data.materials.append(m); return o
body=import_ply(os.path.join(OUT,"sculpt-body.ply"),"sculpt-body")
down=import_ply(os.path.join(OUT,"soft-down-groom.ply"),"soft-down-groom")
vmat("Cream_white_mesoptile_body_PBR",body,.96,.68,.15); vmat("Ivory_curved_down_fibres_PBR",down,.99,.82,.08)
body.data=body.data.copy()
body_before=len(body.data.polygons)
if body_before>9000:
 mod=body.modifiers.new("Mobile_body_LOD","DECIMATE"); mod.ratio=9000/float(body_before)
 bpy.context.view_layer.objects.active=body; body.select_set(True); bpy.ops.object.modifier_apply(modifier=mod.name)
anchors=json.load(open(os.path.join(OUT,"facial-anchors.json"),encoding="utf-8"))
eye=mat("Deep_walnut_recessed_eyes",(.018,.012,.009),.12); catch=mat("Warm_eye_catchlight",(1,.94,.82),.20)
bill=mat("Short_ivory_hooked_bill",(.72,.55,.36),.48); feet=mat("Muted_warm_gray_feet",(.36,.30,.24),.78)
claw=mat("Dark_horn_claws",(.10,.065,.04),.42); lid=mat("Soft_warm_eye_edge",(.63,.49,.35),.90)
for a in anchors["eyes"]:
 side=a["side"]; x=a["x"]; y=a["y"]; zs=a["z_surface"]; zc=zs-.012
 sphere("Recessed_dark_eye_"+side,(x,y,zc),(.046,.052,.031),eye)
 sphere("Eye_catchlight_"+side,(x-.012,y+.018,zc-.027),(.008,.009,.004),catch,16,10)
 pts=[]
 for i in range(22):
  ang=math.pi*(.12+.76*i/21); pts.append((x+.050*math.cos(ang),y-.056*math.sin(ang),zs-.014))
 curve("Subtle_lower_lid_"+side,pts,[.34]*len(pts),lid,.0022,2)
b=anchors["bill"]
curve("Short_hooked_ivory_bill",[(0,.245,b["start_z"]-.004),(0,.205,b["mid_z"]-.045),(0,.145,b["tip_z"]-.035)],[1,.58,.035],bill,.026,4)
def foot(x,side):
 curve("Feather_hidden_tarsus_"+side,[(x,-.555,.015),(x,-.625,0),(x,-.662,-.025)],[.95,.72,.45],feet,.019,3)
 toes=[
 [(x,-.658,-.025),(x-.035,-.690,-.075),(x-.060,-.716,-.095)],
 [(x,-.658,-.025),(x-.008,-.700,-.105),(x-.010,-.728,-.125)],
 [(x,-.658,-.025),(x+.035,-.690,-.075),(x+.060,-.716,-.095)],
 [(x,-.658,.005),(x+.010,-.690,.060),(x+.015,-.712,.085)]]
 for i,p in enumerate(toes):
  curve("Toe_"+side+"_"+str(i+1),p,[.84,.58,.28],feet,.015,3)
  curve("Claw_"+side+"_"+str(i+1),[p[-1],(p[-1][0],p[-1][1]-.010,p[-1][2]-.020)],[.75,.03],claw,.0055,2)
foot(-.215,"L"); foot(.215,"R")
scene=bpy.context.scene; scene.render.engine="CYCLES"; scene.cycles.device="CPU"; scene.cycles.samples=24; scene.cycles.use_denoising=False
scene.render.threads_mode="FIXED"; scene.render.threads=4
scene.render.resolution_x=640; scene.render.resolution_y=640; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"; scene.render.film_transparent=False
scene.view_settings.view_transform="Standard"; scene.view_settings.look="Medium High Contrast"; scene.view_settings.exposure=0; scene.view_settings.gamma=1
scene.world.use_nodes=True; bg=scene.world.node_tree.nodes.get("Background"); bg.inputs["Color"].default_value=(.60,.56,.49,1); bg.inputs["Strength"].default_value=.72
def light(name,loc,energy,size,color):
 d=bpy.data.lights.new(name,"AREA"); d.energy=energy; d.shape="DISK"; d.size=size; d.color=color
 o=bpy.data.objects.new(name,d); bpy.context.collection.objects.link(o); o.location=loc
 o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat("-Z","Y").to_euler()
light("Large_soft_key",(-3,3.8,-4),210,4.5,(1,.92,.82)); light("Warm_fill",(3.2,1.2,-2),185,4,(1,.94,.84)); light("Cream_rim",(0,2.8,3.4),135,3.5,(1,.92,.82))
def camera(name,loc):
 d=bpy.data.cameras.new(name); c=bpy.data.objects.new(name,d); bpy.context.collection.objects.link(c); c.location=loc
 direction=(Vector((0,.06,0))-c.location).normalized(); right=direction.cross(Vector((0,1,0)))
 if right.length<1e-6: right=Vector((1,0,0))
 right.normalize(); up=right.cross(direction).normalized(); c.rotation_euler=Matrix((right,up,-direction)).transposed().to_euler()
 d.type="ORTHO"; d.ortho_scale=2.02; scene.camera=c
views={"front":(0,0,-3.5),"quarter":(2.6,0,-2.9),"side":(3.5,0,0),"back":(0,0,3.5)}
rd=os.path.join(OUT,"renders"); os.makedirs(rd,exist_ok=True)
for name,loc in views.items():
 camera("Camera_"+name,loc); scene.render.filepath=os.path.join(rd,name+".png"); bpy.ops.render.render(write_still=True)
glb=os.path.join(OUT,"tyto-castanops-juvenile-run482.glb")
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=glb,export_format="GLB",export_apply=True,export_colors=True,export_materials="EXPORT",export_yup=False)
stats={"run":482,"attempt":2,"blender_version":bpy.app.version_string,"render_engine":"Cycles CPU",
"body_faces_before":body_before,"body_faces_after":len(body.data.polygons),"down_faces":len(down.data.polygons),
"mesh_objects":sum(o.type=="MESH" for o in scene.objects),"glb_bytes":os.path.getsize(glb),
"glb_path":os.path.basename(glb),"render_views":sorted(os.listdir(rd)),"release":"ART_UNAPPROVED_NO_RELEASE"}
if not os.path.isfile(glb) or os.path.getsize(glb)<10000: raise RuntimeError("GLB export failed")
with open(os.path.join(OUT,"blender-export.json"),"w") as f: json.dump(stats,f,indent=2)
print(json.dumps(stats,indent=2)); print("RUN482_ATTEMPT002_BLENDER_EXPORT_OK")
