#!/usr/bin/env python3
"""Run484 attempt 013: isolate the authored rigged Barn Owl body from its collider and inspect it at correct scale."""
import bpy, os, sys, json, hashlib, math
from mathutils import Vector

args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
if len(args)<2: raise RuntimeError("expected output directory and source GLB")
OUT=os.path.abspath(args[0]); SRC=os.path.abspath(args[1]); os.makedirs(OUT,exist_ok=True)
raw=open(SRC,"rb").read()
if raw[:4]!=b"glTF": raise RuntimeError("not a GLB")
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=SRC)
scene=bpy.context.scene
# The source asset includes a large helper/collider Icosphere. It must not affect camera framing or ship in the derived pet.
removed=[]
for obj in list(scene.objects):
    if obj.type=="MESH" and (obj.name.lower()=="icosphere" or (len(obj.data.vertices)<=100 and max(obj.dimensions)>1.0)):
        removed.append({"name":obj.name,"vertices":len(obj.data.vertices),"dimensions":[float(x) for x in obj.dimensions]})
        bpy.data.objects.remove(obj,do_unlink=True)
mesh_objs=[o for o in scene.objects if o.type=="MESH"]
armatures=[o for o in scene.objects if o.type=="ARMATURE"]
if not mesh_objs or not armatures: raise RuntimeError("expected skinned mesh and armature")
# Use the body mesh alone to calculate correct framing.
coords=[obj.matrix_world @ v.co for obj in mesh_objs for v in obj.data.vertices]
mins=[min(float(v[i]) for v in coords) for i in range(3)]
maxs=[max(float(v[i]) for v in coords) for i in range(3)]
dims=[maxs[i]-mins[i] for i in range(3)]
center=Vector([(mins[i]+maxs[i])*.5 for i in range(3)])
height_axis=max(range(3),key=lambda i:dims[i])
up=Vector((1 if height_axis==0 else 0,1 if height_axis==1 else 0,1 if height_axis==2 else 0))
other=[i for i in range(3) if i!=height_axis]
depth_axis_i=min(other,key=lambda i:dims[i])
width_axis_i=next(i for i in other if i!=depth_axis_i)
depth=Vector(tuple(1 if i==depth_axis_i else 0 for i in range(3)))
width=Vector(tuple(1 if i==width_axis_i else 0 for i in range(3)))
height=dims[height_axis]
if height<=0: raise RuntimeError("invalid body height")
# Record rig structure and skin weights to guide a later juvenile retarget, without guessing bone names.
rig=[]
for arm in armatures:
    bones=[]
    for b in arm.data.bones:
        bones.append({"name":b.name,"parent":b.parent.name if b.parent else None,"head":[round(float(x),6) for x in b.head_local],"tail":[round(float(x),6) for x in b.tail_local],"length":round(float(b.length),6),"deform":bool(b.use_deform)})
    rig.append({"name":arm.name,"bones":bones})
groups=[]
for obj in mesh_objs:
    for vg in obj.vertex_groups:
        weights=[]
        for v in obj.data.vertices:
            try: weights.append(vg.weight(v.index))
            except RuntimeError: pass
        if weights:
            groups.append({"object":obj.name,"name":vg.name,"weighted_vertices":len(weights),"mean_weight":round(sum(weights)/len(weights),4),"max_weight":round(max(weights),4)})
actions=[]
for a in bpy.data.actions:
    actions.append({"name":a.name,"frame_range":[float(a.frame_range[0]),float(a.frame_range[1])],"fcurves":len(a.fcurves)})
# neutral rest render
for obj in list(scene.objects):
    if obj.type in {"CAMERA","LIGHT"}: bpy.data.objects.remove(obj,do_unlink=True)
scene.render.engine="CYCLES"; scene.cycles.device="CPU"; scene.cycles.samples=48
scene.cycles.use_denoising=True; scene.render.threads_mode="FIXED"; scene.render.threads=4
scene.render.resolution_x=960; scene.render.resolution_y=960; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"; scene.render.film_transparent=False
scene.view_settings.view_transform="AgX"; scene.view_settings.look="AgX - Medium High Contrast"; scene.view_settings.exposure=-0.2
scene.world.use_nodes=True
bg=scene.world.node_tree.nodes.get("Background"); bg.inputs["Color"].default_value=(0.82,0.78,0.71,1); bg.inputs["Strength"].default_value=.65

def area(name,loc,energy,size,color):
    data=bpy.data.lights.new(name,"AREA"); data.energy=energy; data.shape="DISK"; data.size=size; data.color=color
    obj=bpy.data.objects.new(name,data); scene.collection.objects.link(obj); obj.location=loc
    obj.rotation_euler=(center-obj.location).to_track_quat("-Z","Y").to_euler()
span=max(dims)
area("Large soft key",center+Vector((-2,-3,3))*span*1.8,1100,span*2.1,(1,.93,.84))
area("Soft fill",center+Vector((2,-1,1))*span*1.5,720,span*2.0,(.88,.93,1))
area("Warm rim",center+Vector((0,2,2))*span*1.8,850,span*1.8,(1,.88,.72))

def render_view(name,direction):
    data=bpy.data.cameras.new("Camera_"+name); cam=bpy.data.objects.new("Camera_"+name,data); scene.collection.objects.link(cam)
    cam.location=center+direction.normalized()*span*3.2
    cam.rotation_euler=(center-cam.location).to_track_quat("-Z","Y").to_euler()
    data.type="ORTHO"; data.ortho_scale=max(dims[width_axis_i],height)*1.22
    scene.camera=cam
    scene.render.filepath=os.path.join(OUT,"renders",name+".png")
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam,do_unlink=True)
os.makedirs(os.path.join(OUT,"renders"),exist_ok=True)
views={"front":-depth,"quarter":(-depth+width*.7).normalized(),"side":width,"back":depth}
for name,direction in views.items(): render_view(name,direction)
# Export cleaned real skinned model, preserving original materials, skeleton and animation actions.
bpy.ops.object.select_all(action="DESELECT")
for obj in mesh_objs+armatures: obj.select_set(True)
bpy.context.view_layer.objects.active=armatures[0]
out_glb=os.path.join(OUT,"barn-owl-clean-rigged.glb")
bpy.ops.export_scene.gltf(filepath=out_glb,export_format="GLB",use_selection=True,export_animations=True,export_skins=True,export_morph=True,export_materials="EXPORT")
stats={
 "run":484,"attempt":13,"state":"CLEAN_AUTHORED_RIG_SOURCE_PENDING_JUVENILE_RETARGET",
 "source_file":os.path.basename(SRC),"source_bytes":len(raw),"source_sha256":hashlib.sha256(raw).hexdigest(),
 "removed_helpers":removed,"blender_version":bpy.app.version_string,"render_engine":"Cycles CPU",
 "body_bounds":{"min":mins,"max":maxs,"dimensions":dims,"vertical_axis":"XYZ"[height_axis],"height":height},
 "mesh_objects":[{"name":o.name,"vertices":len(o.data.vertices),"polygons":len(o.data.polygons),"dimensions":[float(x) for x in o.dimensions],"vertex_groups":[g.name for g in o.vertex_groups]} for o in mesh_objs],
 "armatures":rig,"actions":actions,"weight_groups":groups,
 "render_views":["front","quarter","side","back"],
 "export":{"file":os.path.basename(out_glb),"bytes":os.path.getsize(out_glb),"sha256":hashlib.sha256(open(out_glb,"rb").read()).hexdigest()},
 "license":{"source":"Barn Owl by vinish.dev","url":"https://vinish.dev/free-3d-models/","license":"CC BY 4.0","credit":"Barn Owl by vinish.dev (https://vinish.dev/free-3d-models/), CC BY 4.0; modified by removing helper collider and reframing."},
 "release":"ART_UNAPPROVED_NO_RELEASE","physical_phone_gpu":"NOT_TESTED","paid_generation":False
}
with open(os.path.join(OUT,"rig-inspection.json"),"w") as f: json.dump(stats,f,indent=2)
print(json.dumps({"body_bounds":stats["body_bounds"],"removed_helpers":removed,"mesh_objects":stats["mesh_objects"],"armatures":[{"name":a["name"],"bones":[b["name"] for b in a["bones"]]} for a in rig],"actions":actions,"export":stats["export"]},indent=2))
