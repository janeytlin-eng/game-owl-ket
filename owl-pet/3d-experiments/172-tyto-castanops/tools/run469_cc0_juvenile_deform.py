import bpy, bmesh, json, math, hashlib
from pathlib import Path
from mathutils import Vector
import numpy as np

ROOT = Path("qa-out/run469")
ROOT.mkdir(parents=True, exist_ok=True)
SOURCE = ROOT / "mint-barn-owl-cc0.glb"
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(SOURCE))
mesh_objs = [o for o in bpy.context.scene.objects if o.type == "MESH" and len(o.data.polygons)]
if not mesh_objs: raise RuntimeError("No mesh imported from CC0 donor")
for o in mesh_objs:
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    o.select_set(False)
bpy.ops.object.select_all(action="DESELECT")
for o in mesh_objs: o.select_set(True)
bpy.context.view_layer.objects.active = max(mesh_objs, key=lambda x: len(x.data.polygons))
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.separate(type="LOOSE")
bpy.ops.object.mode_set(mode="OBJECT")
parts = [o for o in bpy.context.scene.objects if o.type == "MESH" and len(o.data.polygons)]

def bounds(o):
    pts=[o.matrix_world @ Vector(c) for c in o.bound_box]
    lo=Vector((min(p[i] for p in pts) for i in range(3)))
    hi=Vector((max(p[i] for p in pts) for i in range(3)))
    return lo,hi,hi-lo,(lo+hi)/2
pre=[]
for o in parts:
    lo,hi,d,c=bounds(o)
    pre.append({"name":o.name,"faces":len(o.data.polygons),"vertices":len(o.data.vertices),
                "bounds_min":list(lo),"bounds_max":list(hi),"dimensions":list(d),"center":list(c)})
pre.sort(key=lambda x:x["faces"],reverse=True)
(ROOT/"loose_component_audit.json").write_text(json.dumps(pre,indent=2))
all_lo=Vector((min(x["bounds_min"][i] for x in pre) for i in range(3)))
all_hi=Vector((max(x["bounds_max"][i] for x in pre) for i in range(3)))
all_d=all_hi-all_lo
H=max(all_d.z,1e-6); W=max(all_d.x,1e-6); D=max(all_d.y,1e-6)
removed=[]; kept=[]
for o in parts:
    lo,hi,d,c=bounds(o)
    rod = d.z > 0.14*H and d.x < 0.15*W and d.y < 0.15*D and c.z < all_lo.z + 0.42*H
    disk = d.z < 0.07*H and max(d.x,d.y) > 0.28*max(W,D) and c.z < all_lo.z + 0.12*H
    perch = d.x > 0.32*W and d.z < 0.075*H and c.z < all_lo.z + 0.38*H and d.y < 0.16*D
    if rod or disk or perch:
        removed.append({"name":o.name,"faces":len(o.data.polygons),"reason":"stand_rod" if rod else "stand_base" if disk else "perch"})
        bpy.data.objects.remove(o,do_unlink=True)
    else: kept.append(o)
if not kept: raise RuntimeError("Support filtering removed every mesh component")
body_lo=Vector((min(bounds(o)[0][i] for o in kept) for i in range(3)))
body_hi=Vector((max(bounds(o)[1][i] for o in kept) for i in range(3)))
body_d=body_hi-body_lo; body_c=(body_lo+body_hi)/2
(ROOT/"support_removal.json").write_text(json.dumps({
    "removed":removed,"kept_components":len(kept),"support_components_removed":len(removed),
    "support_may_remain_fused":len(removed)==0,"body_bounds_min":list(body_lo),
    "body_bounds_max":list(body_hi),"body_dimensions":list(body_d)},indent=2))
diffuse = next((im for im in bpy.data.images if "diffuse" in im.name.lower()), None)
if diffuse:
    w,h=diffuse.size
    px=np.asarray(diffuse.pixels[:],dtype=np.float32).reshape((h,w,4))
    rgb=px[:,:,:3]; lum=0.2126*rgb[:,:,0]+0.7152*rgb[:,:,1]+0.0722*rgb[:,:,2]
    mask=lum>0.18; cream=np.array([0.965,0.946,0.885],dtype=np.float32)
    rgb[mask]=0.38*rgb[mask]+0.62*cream
    rng=np.random.default_rng(172469)
    noise=rng.normal(0,0.0035,size=(h,w,1)).astype(np.float32)
    rgb[mask]=np.clip(rgb[mask]+np.broadcast_to(noise,(h,w,1))[mask],0,1)
    diffuse.pixels[:]=px.reshape(-1).tolist(); diffuse.pack()
for mat in bpy.data.materials:
    if mat.use_nodes:
        for node in mat.node_tree.nodes:
            if node.type=="BSDF_PRINCIPLED":
                node.inputs["Metallic"].default_value=0.0
                node.inputs["Roughness"].default_value=0.88
base_data=[(o,o.data.copy()) for o in kept]
variants=[
 {"name":"juvenile-v1","z_compact":0.80,"body_widen":1.18,"head_scale":1.08,"wing_tuck":0.10,"tail_tuck":0.22,"smooth":2,"microrelief":0.0018},
 {"name":"juvenile-v2","z_compact":0.72,"body_widen":1.27,"head_scale":1.14,"wing_tuck":0.18,"tail_tuck":0.34,"smooth":4,"microrelief":0.0030}
]
reports=[]
for spec in variants:
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    objs=[]
    for old,data in base_data:
        new=bpy.data.objects.new(old.name+"_"+spec["name"],data.copy())
        bpy.context.scene.collection.objects.link(new); objs.append(new)
    lo=body_lo.copy(); hi=body_hi.copy(); dims=body_d.copy(); center=body_c.copy()
    H=max(dims.z,1e-6); W=max(dims.x,1e-6); D=max(dims.y,1e-6)
    for o in objs:
        vg=o.vertex_groups.new(name="soft_body")
        for v in o.data.vertices:
            x,y,z=v.co; zn=(z-lo.z)/H
            head=max(0.0,min(1.0,(zn-0.58)/0.28)); head=head*head*(3-2*head)
            chest=math.exp(-((zn-0.43)/0.20)**2)
            wing=max(0.0,min(1.0,abs(x-center.x)/(0.46*W+1e-6)))
            wing*=max(0.0,min(1.0,(0.78-zn)/0.45))
            rear=max(0.0,min(1.0,(center.y-y)/(0.42*D+1e-6)))
            rear*=max(0.0,min(1.0,(0.58-zn)/0.42))
            xx=center.x+(x-center.x)*(spec["body_widen"]*(1+0.05*head)*(1-spec["wing_tuck"]*wing))
            yy=center.y+(y-center.y)*(0.96+0.08*head)*(1-spec["tail_tuck"]*rear)
            zz=center.z+(z-center.z)*spec["z_compact"]+0.025*H*chest
            v.co=(xx,yy,zz)
            weight=max(0.0,min(1.0,(0.82-zn)/0.32))
            if y>center.y+0.12*D and zn>0.62: weight*=0.12
            if weight>0.01: vg.add([v.index],weight,"REPLACE")
        sm=o.modifiers.new("juvenile_soft_rounding","SMOOTH")
        sm.factor=0.28; sm.iterations=spec["smooth"]; sm.vertex_group=vg.name
        tex=bpy.data.textures.new(o.name+"_microdown",type="CLOUDS")
        tex.noise_scale=0.018; tex.noise_depth=2
        dis=o.modifiers.new("microdown_surface_relief","DISPLACE")
        dis.texture=tex; dis.strength=spec["microrelief"]; dis.mid_level=0.5; dis.vertex_group=vg.name
        bpy.context.view_layer.objects.active=o
        bpy.ops.object.modifier_apply(modifier=sm.name); bpy.ops.object.modifier_apply(modifier=dis.name)
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join()
    bird=bpy.context.view_layer.objects.active; bird.name=spec["name"]
    scene=bpy.context.scene; scene.render.engine="CYCLES"; scene.cycles.samples=32; scene.cycles.use_denoising=False
    scene.render.resolution_x=768; scene.render.resolution_y=768; scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"; scene.world.color=(0.24,0.23,0.21)
    for obj in list(scene.objects):
        if obj.type in {"LIGHT","CAMERA"}: bpy.data.objects.remove(obj,do_unlink=True)
    def area(name,loc,power,size):
        ld=bpy.data.lights.new(name,"AREA"); ld.energy=power; ld.shape="DISK"; ld.size=size
        ob=bpy.data.objects.new(name,ld); scene.collection.objects.link(ob); ob.location=loc
        ob.rotation_euler=(center-ob.location).to_track_quat("-Z","Z").to_euler()
    scale=max(dims)
    area("soft_key",center+Vector((-2.8,3.8,3.2))*scale,700,3.5*scale)
    area("soft_fill",center+Vector((3.2,1.2,-1.8))*scale,320,3.0*scale)
    cd=bpy.data.cameras.new("qa_camera"); cam=bpy.data.objects.new("qa_camera",cd); scene.collection.objects.link(cam); scene.camera=cam
    cd.type="ORTHO"; cd.ortho_scale=1.55*scale
    views=[("front",Vector((0,4,0.65))),("quarter",Vector((3,4,0.65))),("side",Vector((4,0,0.65))),("back",Vector((0,-4,0.65)))]
    for view,dirv in views:
        cam.location=center+dirv*scale
        cam.rotation_euler=(center-cam.location).to_track_quat("-Z","Z").to_euler()
        scene.render.filepath=str(ROOT/f"{spec['name']}_{view}.png"); bpy.ops.render.render(write_still=True)
    out=ROOT/(spec["name"]+".glb")
    bpy.ops.object.select_all(action="DESELECT"); bird.select_set(True); bpy.context.view_layer.objects.active=bird
    bpy.ops.export_scene.gltf(filepath=str(out),export_format="GLB",use_selection=True,export_apply=True,
       export_materials="EXPORT",export_cameras=False,export_lights=False,export_animations=False)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(out))
    imported=[o for o in bpy.context.scene.objects if o.type=="MESH"]
    verts=sum(len(o.data.vertices) for o in imported); faces=sum(len(o.data.polygons) for o in imported)
    bmin=[float(min((o.matrix_world @ Vector(c))[i] for o in imported for c in o.bound_box)) for i in range(3)]
    bmax=[float(max((o.matrix_world @ Vector(c))[i] for o in imported for c in o.bound_box)) for i in range(3)]
    report={"variant":spec["name"],"bytes":out.stat().st_size,"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
      "mesh_objects_after_reimport":len(imported),"vertices":verts,"triangles":faces,"bounds":[bmin,bmax],
      "removed_support_components":removed,"rendered_views":["front","quarter","side","back"],
      "texture_recolor":"cream-white diffuse atlas; dark pixels retained","microrelief_strength":spec["microrelief"]}
    reports.append(report); (ROOT/(spec["name"]+"_metrics.json")).write_text(json.dumps(report,indent=2))
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
(ROOT/"build_summary.json").write_text(json.dumps({"source":"Mint CC0 Barn Owl adult donor; not scientific juvenile evidence",
 "support_components_removed":removed,"variants":reports,"visual_status":"PENDING_HUMAN_REVIEW","release":"NO_RELEASE"},indent=2))
print(json.dumps(reports,indent=2))
