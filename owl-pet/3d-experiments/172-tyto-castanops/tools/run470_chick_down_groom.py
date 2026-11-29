import bpy, json, math, hashlib
from pathlib import Path
from mathutils import Vector
import numpy as np

ROOT=Path("qa-out/run470"); ROOT.mkdir(parents=True,exist_ok=True)
SOURCE=ROOT/"mint-barn-owl-cc0.glb"
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(SOURCE))
mesh_objs=[o for o in bpy.context.scene.objects if o.type=="MESH" and len(o.data.polygons)]
if not mesh_objs: raise RuntimeError("No mesh imported")
for o in mesh_objs:
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); o.select_set(False)
bpy.ops.object.select_all(action="DESELECT")
for o in mesh_objs:o.select_set(True)
bpy.context.view_layer.objects.active=max(mesh_objs,key=lambda x:len(x.data.polygons))
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.separate(type="LOOSE"); bpy.ops.object.mode_set(mode="OBJECT")
parts=[o for o in bpy.context.scene.objects if o.type=="MESH" and len(o.data.polygons)]
def bounds(o):
    pts=[o.matrix_world@Vector(c) for c in o.bound_box]
    lo=Vector((min(p[i] for p in pts) for i in range(3)))
    hi=Vector((max(p[i] for p in pts) for i in range(3)))
    return lo,hi,hi-lo,(lo+hi)/2
audit=[]
for o in parts:
    lo,hi,d,c=bounds(o)
    audit.append({"name":o.name,"faces":len(o.data.polygons),"vertices":len(o.data.vertices),
      "bounds_min":list(lo),"bounds_max":list(hi),"dimensions":list(d),"center":list(c)})
(ROOT/"component_audit.json").write_text(json.dumps({"component_count":len(audit),"components":audit},indent=2))
# The pinned source GLB is a single adult donor whose disconnected islands include its stand,
# wings, tail and facial details. Keep only the central torso, lower belly, heart disc and tiny
# front-facing eye/bill details. No primitive bird body is substituted.
body_parts=[o for o in parts if o.name in {"Mesh.003","Mesh.001"}]
face_parts=[]
for o in parts:
    if o in body_parts: continue
    lo,hi,d,c=bounds(o)
    if o.name=="Mesh.286":
        face_parts.append(o); continue
    small_front = (len(o.data.polygons)<=100 and c.y < -0.65 and 0.35 < c.z < 0.92 and abs(c.x)<0.23)
    upper_face_trim = (len(o.data.polygons)<=100 and c.y < -0.55 and c.z > 0.72 and abs(c.x)<0.29)
    if small_front or upper_face_trim: face_parts.append(o)
if len(body_parts)<2: raise RuntimeError("Pinned torso components Mesh.003/Mesh.001 not found")
if not any(o.name=="Mesh.286" for o in face_parts): raise RuntimeError("Heart facial-disc component Mesh.286 not found")
kept_names={o.name for o in body_parts+face_parts}
removed=[{"name":o.name,"faces":len(o.data.polygons),"reason":"adult_wing_tail_or_perch_removed"} for o in parts if o.name not in kept_names]
def join_parts(items,name):
    bpy.ops.object.select_all(action="DESELECT")
    for o in items:o.select_set(True)
    bpy.context.view_layer.objects.active=max(items,key=lambda x:len(x.data.polygons))
    bpy.ops.object.join()
    obj=bpy.context.view_layer.objects.active; obj.name=name
    return obj
body_component_names=[o.name for o in body_parts]
face_component_names=[o.name for o in face_parts]
body_component_records=[{"name":o.name,"faces":len(o.data.polygons)} for o in body_parts]
face_component_records=[{"name":o.name,"faces":len(o.data.polygons)} for o in face_parts]
body=join_parts(body_parts,"juvenile_torso_source")
face=join_parts(face_parts,"juvenile_heart_face_source")
base_body_mesh=body.data.copy()
base_face_mesh=face.data.copy()
body_lo,body_hi,body_d,body_c=bounds(body)
H=max(body_d.z,1e-6); W=max(body_d.x,1e-6); D=max(body_d.y,1e-6)
(ROOT/"selection_audit.json").write_text(json.dumps({
 "source_sha256":"d8cb600b65b0be40eb93d50de0fe4c3f68ba2460c5008db63b8e831a12863aa2",
 "kept_body_components":body_component_records,
 "kept_face_components":face_component_records,
 "removed_component_count":len(removed),"removed_components":removed,
 "body_bounds_min":list(body_lo),"body_bounds_max":list(body_hi),"body_dimensions":list(body_d)},indent=2))
# Recolor the diffuse atlas to low-saturation ivory; preserve dark eye and bill values.
diffuse=next((im for im in bpy.data.images if "diffuse" in im.name.lower()),None)
if diffuse:
    w,h=diffuse.size; px=np.asarray(diffuse.pixels[:],dtype=np.float32).reshape((h,w,4))
    rgb=px[:,:,:3]; lum=0.2126*rgb[:,:,0]+0.7152*rgb[:,:,1]+0.0722*rgb[:,:,2]
    mask=lum>0.18; cream=np.array([0.97,0.95,0.89],dtype=np.float32)
    rgb[mask]=0.32*rgb[mask]+0.68*cream
    rng=np.random.default_rng(470172); noise=rng.normal(0,0.003,size=(h,w,1)).astype(np.float32)
    rgb[mask]=np.clip(rgb[mask]+np.broadcast_to(noise,(h,w,1))[mask],0,1)
    diffuse.pixels[:]=px.reshape(-1).tolist(); diffuse.pack()
for mat in bpy.data.materials:
    if mat.use_nodes:
        for node in mat.node_tree.nodes:
            if node.type=="BSDF_PRINCIPLED":
                node.inputs["Metallic"].default_value=0.0
                node.inputs["Roughness"].default_value=0.92

variants=[
 {"name":"chick-v1","z_compact":0.72,"body_widen":1.28,"head_scale":1.12,"tufts":5000,"fuzz_min":0.005,"fuzz_max":0.009,"smooth":4,"relief":0.0018},
 {"name":"chick-v2","z_compact":0.64,"body_widen":1.38,"head_scale":1.20,"tufts":7000,"fuzz_min":0.006,"fuzz_max":0.011,"smooth":6,"relief":0.0025}
]
reports=[]
for spec in variants:
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    torso=bpy.data.objects.new("cream_down_torso_"+spec["name"],base_body_mesh.copy()); bpy.context.scene.collection.objects.link(torso)
    maskface=bpy.data.objects.new("heart_face_"+spec["name"],base_face_mesh.copy()); bpy.context.scene.collection.objects.link(maskface)
    for obj in (torso,maskface):
        for v in obj.data.vertices:
            x,y,z=v.co; zn=(z-body_lo.z)/H
            head=max(0.0,min(1.0,(zn-0.58)/0.28)); head=head*head*(3-2*head)
            chest=math.exp(-((zn-0.44)/0.21)**2)
            xx=body_c.x+(x-body_c.x)*spec["body_widen"]*(1+(spec["head_scale"]-1)*head)
            yy=body_c.y+(y-body_c.y)*(0.94+0.05*head)
            zz=body_c.z+(z-body_c.z)*spec["z_compact"]*(1+0.04*head)
            if obj==torso: xx=body_c.x+(xx-body_c.x)*(1+0.09*chest); yy+=0.035*D*chest
            v.co=(xx,yy,zz)
        for p in obj.data.polygons:p.use_smooth=True
    # Smooth and subtly displace only the torso; facial disc and eye geometry remain crisp.
    sm=torso.modifiers.new("rounded_juvenile_body","SMOOTH"); sm.factor=0.34; sm.iterations=spec["smooth"]
    bpy.context.view_layer.objects.active=torso; bpy.ops.object.modifier_apply(modifier=sm.name)
    tex=bpy.data.textures.new(spec["name"]+"_down_relief",type="CLOUDS"); tex.noise_scale=0.025; tex.noise_depth=2
    dis=torso.modifiers.new("micro_mesoptile_relief","DISPLACE"); dis.texture=tex; dis.strength=spec["relief"]; dis.mid_level=0.5
    bpy.ops.object.modifier_apply(modifier=dis.name)
    # Build a dense, very short, tapered 3D down coat sampled from the actual torso surface.
    torso.data.calc_loop_triangles()
    tris=torso.data.loop_triangles
    verts=np.asarray([v.co[:] for v in torso.data.vertices],dtype=np.float32)
    tri_idx=np.asarray([t.vertices[:] for t in tris],dtype=np.int32)
    a=verts[tri_idx[:,0]]; b=verts[tri_idx[:,1]]; c=verts[tri_idx[:,2]]
    cross=np.cross(b-a,c-a); areas=np.linalg.norm(cross,axis=1)*0.5
    valid=areas>1e-10
    tri_idx=tri_idx[valid]; a=a[valid]; b=b[valid]; c=c[valid]; cross=cross[valid]; areas=areas[valid]
    rng=np.random.default_rng(470000+spec["tufts"])
    pick=rng.choice(len(tri_idx),size=spec["tufts"],replace=True,p=areas/areas.sum())
    u=np.sqrt(rng.random(spec["tufts"])); v=rng.random(spec["tufts"])
    pts=(1-u)[:,None]*a[pick]+(u*(1-v))[:,None]*b[pick]+(u*v)[:,None]*c[pick]
    normals=cross[pick]/np.maximum(np.linalg.norm(cross[pick],axis=1)[:,None],1e-9)
    radial=pts-np.array(body_c[:],dtype=np.float32)[None,:]
    flip=np.sum(normals*radial,axis=1)<0; normals[flip]*=-1
    # Exclude the front upper head zone so the heart disc and eyes stay completely readable.
    keepmask=~((pts[:,1] < body_c.y-0.08*D) & (pts[:,2] > body_c.z+0.24*H))
    pts=pts[keepmask]; normals=normals[keepmask]
    fuzz_v=[]; fuzz_f=[]
    for p,n in zip(pts,normals):
        ref=np.array([0,0,1],dtype=np.float32)
        if abs(float(np.dot(n,ref)))>0.88: ref=np.array([1,0,0],dtype=np.float32)
        t=np.cross(n,ref); t/=max(np.linalg.norm(t),1e-9)
        bvec=np.cross(n,t); bvec/=max(np.linalg.norm(bvec),1e-9)
        base_index=len(fuzz_v)
        for j in range(3):
            ang=(2*math.pi*j/3)+float(rng.uniform(-0.22,0.22))
            dvec=t*math.cos(ang)+bvec*math.sin(ang)
            length=float(rng.uniform(spec["fuzz_min"],spec["fuzz_max"]))
            width=float(rng.uniform(0.00075,0.00135))
            curve=t*float(rng.uniform(-0.0012,0.0012))+bvec*float(rng.uniform(-0.0012,0.0012))
            origin=p+n*0.00025
            i=len(fuzz_v)
            fuzz_v.extend([
              tuple(origin-dvec*width*0.5),tuple(origin+dvec*width*0.5),
              tuple(origin+n*length*0.55-dvec*width*0.22+curve),
              tuple(origin+n*length*0.55+dvec*width*0.22+curve),
              tuple(origin+n*length+curve*1.45)])
            fuzz_f.extend([(i,i+1,i+2),(i+1,i+3,i+2),(i+2,i+3,i+4)])
    fuzz_mesh=bpy.data.meshes.new(spec["name"]+"_down_groom_mesh"); fuzz_mesh.from_pydata(fuzz_v,[],fuzz_f); fuzz_mesh.update()
    fuzz=bpy.data.objects.new(spec["name"]+"_short_cream_down",fuzz_mesh); bpy.context.scene.collection.objects.link(fuzz)
    furmat=bpy.data.materials.new(spec["name"]+"_cream_down_material"); furmat.diffuse_color=(0.94,0.92,0.85,1); furmat.use_nodes=True
    bs=next(n for n in furmat.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
    bs.inputs["Base Color"].default_value=(0.94,0.92,0.85,1); bs.inputs["Roughness"].default_value=0.96
    fuzz.data.materials.append(furmat)
    for p in fuzz.data.polygons:p.use_smooth=True
    # Compute actual combined geometry dimensions for camera framing.
    bpy.context.view_layer.update()
    objs=[torso,maskface,fuzz]
    allpts=[o.matrix_world@Vector(c) for o in objs for c in o.bound_box]
    lo=Vector((min(p[i] for p in allpts) for i in range(3))); hi=Vector((max(p[i] for p in allpts) for i in range(3)))
    center=(lo+hi)/2; size=max(hi-lo)
    scene=bpy.context.scene; scene.render.engine="CYCLES"; scene.cycles.samples=32; scene.cycles.use_denoising=False
    scene.render.resolution_x=768; scene.render.resolution_y=768; scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"; scene.world.color=(0.24,0.23,0.21)
    def area(name,loc,power,light_size):
        ld=bpy.data.lights.new(name,"AREA"); ld.energy=power; ld.shape="DISK"; ld.size=light_size
        ob=bpy.data.objects.new(name,ld); scene.collection.objects.link(ob); ob.location=loc
        ob.rotation_euler=(center-ob.location).to_track_quat("-Z","Z").to_euler()
    area("soft_key",center+Vector((2.8,-3.8,3.0))*size,720,3.4*size)
    area("soft_fill",center+Vector((-3.2,-1.2,-1.8))*size,300,3.0*size)
    cd=bpy.data.cameras.new("qa_camera"); cam=bpy.data.objects.new("qa_camera",cd); scene.collection.objects.link(cam); scene.camera=cam
    cd.type="ORTHO"; cd.ortho_scale=1.45*size
    views=[("front",Vector((0,-4,0.6))),("quarter",Vector((3,-4,0.6))),("side",Vector((4,0,0.6))),("back",Vector((0,4,0.6)))]
    for view,dirv in views:
        cam.location=center+dirv*size; cam.rotation_euler=(center-cam.location).to_track_quat("-Z","Z").to_euler()
        scene.render.filepath=str(ROOT/(spec["name"]+"_"+view+".png")); bpy.ops.render.render(write_still=True)
    for obj in list(scene.objects):
        if obj.type in {"LIGHT","CAMERA"}: bpy.data.objects.remove(obj,do_unlink=True)
    out=ROOT/(spec["name"]+".glb")
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:o.select_set(True)
    bpy.context.view_layer.objects.active=torso
    bpy.ops.export_scene.gltf(filepath=str(out),export_format="GLB",use_selection=True,export_apply=True,
      export_materials="EXPORT",export_cameras=False,export_lights=False,export_animations=False)
    report={"variant":spec["name"],"bytes":out.stat().st_size,"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
      "torso_vertices":len(torso.data.vertices),"torso_triangles":len(torso.data.polygons),
      "face_vertices":len(maskface.data.vertices),"face_triangles":len(maskface.data.polygons),
      "down_vertices":len(fuzz.data.vertices),"down_triangles":len(fuzz.data.polygons),
      "total_triangles":len(torso.data.polygons)+len(maskface.data.polygons)+len(fuzz.data.polygons),
      "tufts":len(pts),"down_blades":len(pts)*3,"bounds":[list(lo),list(hi)],
      "kept_body_components":body_component_names,"kept_face_components":face_component_names,
      "removed_components":len(removed),"rendered_views":["front","quarter","side","back"],
      "fur_length_range":[spec["fuzz_min"],spec["fuzz_max"]],"release":"NO_RELEASE"}
    reports.append(report); (ROOT/(spec["name"]+"_metrics.json")).write_text(json.dumps(report,indent=2))
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
(ROOT/"build_summary.json").write_text(json.dumps({"source":"Mint CC0 adult Barn Owl donor; not a scientific juvenile reference",
 "kept_body":body_component_names,"kept_face":face_component_names,
 "removed_components":len(removed),"variants":reports,"visual_status":"PENDING_HUMAN_REVIEW","release":"NO_RELEASE"},indent=2))
print(json.dumps(reports,indent=2))
