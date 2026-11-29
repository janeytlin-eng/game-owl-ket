import bpy, json, math, hashlib, random
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import numpy as np

ROOT = Path("qa-out/run471")
ROOT.mkdir(parents=True, exist_ok=True)
SOURCE = ROOT / "run466_hunyuan21_source_ART_UNAPPROVED.glb"

def world_bounds(obj):
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    lo = Vector(tuple(min(p[i] for p in pts) for i in range(3)))
    hi = Vector(tuple(max(p[i] for p in pts) for i in range(3)))
    return lo, hi, hi-lo, (lo+hi)*0.5

def make_mat(name, color, rough=0.9, subsurface=0.0, sheen=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1.0)
    m.use_nodes = True
    bs = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bs.inputs["Base Color"].default_value = (*color, 1.0)
    bs.inputs["Roughness"].default_value = rough
    for key, value in [("Subsurface", subsurface), ("Sheen", sheen), ("Sheen Weight", sheen)]:
        if key in bs.inputs:
            bs.inputs[key].default_value = value
    return m

def smooth_all(obj):
    for p in obj.data.polygons:
        p.use_smooth = True

def apply_mod(obj, mod):
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)

def add_uv_sphere(name, loc, radius, mat, scale=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=radius, location=loc)
    o = bpy.context.object
    o.name = name
    if scale:
        o.scale = scale
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat)
    smooth_all(o)
    return o

def heart_xy(t):
    x = 16.0 * (math.sin(t) ** 3)
    z = 13.0*math.cos(t) - 5.0*math.cos(2*t) - 2.0*math.cos(3*t) - math.cos(4*t)
    return x/16.0, (z + 2.65)/14.35

def ray_front(bvh, x, z, fallback):
    hit = bvh.ray_cast(Vector((x, -3.0, z)), Vector((0, 1, 0)))
    if hit and hit[0] is not None:
        return float(hit[0].y)
    return fallback

def make_heart_face(body, center, dims, face_center_z, variant, mats, out_objects):
    deps = bpy.context.evaluated_depsgraph_get()
    bvh = BVHTree.FromObject(body, deps)
    cx, cy, cz = center
    min_y = cy - dims.y*0.5
    fallback = min_y + dims.y*0.12
    width = 0.29 if variant == "v1" else 0.30
    height = 0.30 if variant == "v1" else 0.31
    seg = 128
    rings = [0.18, 0.36, 0.54, 0.72, 0.88, 1.0]
    verts = [(cx, ray_front(bvh, cx, face_center_z, fallback)-0.042, face_center_z)]
    faces = []
    ring_ids = []
    for ri, scale in enumerate(rings):
        ids=[]
        for j in range(seg):
            t=2*math.pi*j/seg
            hx,hz=heart_xy(t)
            x=cx+hx*width*scale
            z=face_center_z+hz*height*scale
            y=ray_front(bvh,x,z,fallback)-0.018-0.024*(1-scale*scale)
            ids.append(len(verts)); verts.append((x,y,z))
        ring_ids.append(ids)
    first=ring_ids[0]
    for j in range(seg):
        faces.append((0,first[j],first[(j+1)%seg]))
    for ri in range(len(ring_ids)-1):
        a,b=ring_ids[ri],ring_ids[ri+1]
        for j in range(seg):
            j2=(j+1)%seg
            faces.append((a[j],b[j],b[j2],a[j2]))
    mesh=bpy.data.meshes.new("heart_face_disc_"+variant)
    mesh.from_pydata(verts,[],faces); mesh.update()
    disc=bpy.data.objects.new("heart_face_disc_"+variant,mesh)
    bpy.context.scene.collection.objects.link(disc)
    disc.data.materials.append(mats["face"])
    smooth_all(disc)
    out_objects.append(disc)

    # A soft raised rim follows the heart silhouette as a real tube mesh.
    outline=ring_ids[-1]
    tube_v=[]; tube_f=[]; sides=8; radius=0.010
    for j,idx in enumerate(outline):
        p=Vector(verts[idx])
        prev=Vector(verts[outline[(j-1)%seg]])
        nxt=Vector(verts[outline[(j+1)%seg]])
        tangent=(nxt-prev).normalized()
        in_plane=Vector((tangent.z,0,-tangent.x)).normalized()
        depth=Vector((0,1,0))
        for k in range(sides):
            a=2*math.pi*k/sides
            q=p+radius*(math.cos(a)*in_plane+math.sin(a)*depth)
            tube_v.append(tuple(q))
    for j in range(seg):
        j2=(j+1)%seg
        for k in range(sides):
            k2=(k+1)%sides
            a=j*sides+k; b=j2*sides+k; c=j2*sides+k2; d=j*sides+k2
            tube_f.append((a,b,c,d))
    tm=bpy.data.meshes.new("heart_face_rim_mesh_"+variant)
    tm.from_pydata(tube_v,[],tube_f); tm.update()
    rim=bpy.data.objects.new("heart_face_rim_"+variant,tm)
    bpy.context.scene.collection.objects.link(rim)
    rim.data.materials.append(mats["rim"]); smooth_all(rim)
    out_objects.append(rim)

    # Dark, glossy eyes with a small warm iris and catchlight.
    eye_z=face_center_z+0.055
    for side in (-1,1):
        ex=cx+side*0.132
        ey=ray_front(bvh,ex,eye_z,fallback)-0.050
        add_uv_sphere(f"eye_socket_{side}_{variant}",(ex,ey+0.012,eye_z),0.061,mats["rim"],(1.0,0.55,1.0))
        add_uv_sphere(f"iris_{side}_{variant}",(ex,ey-0.012,eye_z),0.047,mats["iris"],(1.0,0.55,1.0))
        add_uv_sphere(f"pupil_{side}_{variant}",(ex,ey-0.032,eye_z),0.029,mats["pupil"],(1.0,0.55,1.0))
        add_uv_sphere(f"catchlight_{side}_{variant}",(ex-0.012,ey-0.050,eye_z+0.015),0.008,mats["highlight"])
        out_objects.extend([bpy.data.objects[f"eye_socket_{side}_{variant}"],bpy.data.objects[f"iris_{side}_{variant}"],bpy.data.objects[f"pupil_{side}_{variant}"],bpy.data.objects[f"catchlight_{side}_{variant}"]])

    # Small tapered bill, pointing down from the heart's lower point.
    bz=face_center_z-0.125
    by=ray_front(bvh,cx,bz,fallback)-0.055
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.030, radius2=0.004, depth=0.105,
                                    location=(cx,by,bz-0.025), rotation=(math.pi,0,0))
    bill=bpy.context.object; bill.name="pale_horn_bill_"+variant
    bill.data.materials.append(mats["bill"]); smooth_all(bill)
    out_objects.append(bill)

def make_down_groom(body, center, dims, face_center_z, count, seed, name, mat):
    mesh=body.data
    mesh.calc_loop_triangles()
    tris=mesh.loop_triangles
    verts=np.asarray([v.co[:] for v in mesh.vertices],dtype=np.float32)
    tri_idx=np.asarray([t.vertices[:] for t in tris],dtype=np.int32)
    a=verts[tri_idx[:,0]]; b=verts[tri_idx[:,1]]; c=verts[tri_idx[:,2]]
    cross=np.cross(b-a,c-a)
    areas=np.linalg.norm(cross,axis=1)*0.5
    valid=areas>1e-10
    a,b,c,cross,areas=a[valid],b[valid],c[valid],cross[valid],areas[valid]
    rng=np.random.default_rng(seed)
    pick=rng.choice(len(areas),size=count,replace=True,p=areas/areas.sum())
    u=np.sqrt(rng.random(count)); v=rng.random(count)
    pts=(1-u)[:,None]*a[pick]+(u*(1-v))[:,None]*b[pick]+(u*v)[:,None]*c[pick]
    norms=cross[pick]/np.maximum(np.linalg.norm(cross[pick],axis=1)[:,None],1e-9)
    radial=pts-np.asarray(center,dtype=np.float32)[None,:]
    flip=np.sum(norms*radial,axis=1)<0
    norms[flip]*=-1
    cx,cy,cz=center
    # Keep the heart face, eye area and feet/claws clear.
    face_mask=(pts[:,1] < cy-dims.y*0.22) & (pts[:,2] > face_center_z-height_for_mask(dims)*0.62) & (pts[:,2] < face_center_z+height_for_mask(dims)*0.72) & (np.abs(pts[:,0]-cx)<dims.x*0.30)
    feet_mask=pts[:,2] < (cz-dims.z*0.36)
    rear_tail_mask=(pts[:,1] > cy+dims.y*0.34) & (pts[:,2] < cz-dims.z*0.08)
    keep=~(face_mask|feet_mask|rear_tail_mask)
    pts,norms=pts[keep],norms[keep]
    rv=[]; rf=[]
    for p,n in zip(pts,norms):
        ref=np.array([0,0,1],dtype=np.float32)
        if abs(float(np.dot(n,ref)))>0.88: ref=np.array([1,0,0],dtype=np.float32)
        t=np.cross(n,ref); t/=max(np.linalg.norm(t),1e-9)
        bvec=np.cross(n,t); bvec/=max(np.linalg.norm(bvec),1e-9)
        for blade in range(2):
            angle=float(rng.uniform(0,2*math.pi))
            d=t*math.cos(angle)+bvec*math.sin(angle)
            side=np.cross(n,d); side/=max(np.linalg.norm(side),1e-9)
            length=float(rng.uniform(0.007,0.013))
            width=float(rng.uniform(0.0028,0.0050))
            thick=float(rng.uniform(0.0014,0.0025))
            lean=d*float(rng.uniform(-0.002,0.002))+side*float(rng.uniform(-0.001,0.001))
            origin=p+n*0.001
            base=[
                origin+d*width+side*thick,
                origin-d*width+side*thick,
                origin-side*thick*1.35
            ]
            tip_center=origin+n*length+lean
            tip_w=width*0.12; tip_t=thick*0.12
            tip=[
                tip_center+d*tip_w+side*tip_t,
                tip_center-d*tip_w+side*tip_t,
                tip_center-side*tip_t*1.35
            ]
            k=len(rv); rv.extend([tuple(x) for x in base+tip])
            rf.extend([(k,k+1,k+4),(k,k+4,k+3),(k+1,k+2,k+5),(k+1,k+5,k+4),
                       (k+2,k,k+3),(k+2,k+3,k+5),(k,k+2,k+1),(k+3,k+4,k+5)])
    gm=bpy.data.meshes.new(name+"_mesh")
    gm.from_pydata(rv,[],rf); gm.update()
    groom=bpy.data.objects.new(name,gm)
    bpy.context.scene.collection.objects.link(groom)
    groom.data.materials.append(mat); smooth_all(groom)
    return groom, len(pts), len(rf)

def height_for_mask(dims):
    return float(dims.z)*0.30

def setup_render(scene, objs, center, size, variant):
    scene.render.engine="CYCLES"
    scene.cycles.samples=32
    scene.cycles.use_denoising=False
    scene.render.resolution_x=768; scene.render.resolution_y=768; scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"
    scene.render.film_transparent=False
    scene.world.color=(0.22,0.21,0.19)
    for o in list(scene.objects):
        if o.type in {"LIGHT","CAMERA"}:
            bpy.data.objects.remove(o,do_unlink=True)
    def area(name, loc, power, light_size):
        ld=bpy.data.lights.new(name,"AREA"); ld.energy=power; ld.shape="DISK"; ld.size=light_size
        ob=bpy.data.objects.new(name,ld); scene.collection.objects.link(ob); ob.location=loc
        ob.rotation_euler=(center-ob.location).to_track_quat("-Z","Y").to_euler()
    area("large_soft_key",center+Vector((-2.8,-3.8,3.2))*size,650,3.5*size)
    area("soft_fill",center+Vector((3.2,-1.2,-1.8))*size,300,3.0*size)
    area("back_rim",center+Vector((0,3.0,2.0))*size,260,2.5*size)
    cd=bpy.data.cameras.new("run471_camera"); cam=bpy.data.objects.new("run471_camera",cd); scene.collection.objects.link(cam); scene.camera=cam
    cd.type="ORTHO"; cd.ortho_scale=1.58*size
    views=[("front",Vector((0,-4,0.45))),("quarter",Vector((3,-4,0.45))),("side",Vector((4,0,0.45))),("back",Vector((0,4,0.45)))]
    for view,direction in views:
        cam.location=center+direction*size
        cam.rotation_euler=(center-cam.location).to_track_quat("-Z","Y").to_euler()
        scene.render.filepath=str(ROOT/(variant+"_"+view+".png"))
        bpy.ops.render.render(write_still=True)

def build_variant(source_obj, spec, mats):
    bpy.ops.object.select_all(action="DESELECT")
    body=source_obj.copy(); body.data=source_obj.data.copy()
    body.hide_render=False; body.hide_viewport=False
    bpy.context.scene.collection.objects.link(body)
    body.name="plush_body_"+spec["name"]
    # Compact the rear silhouette and gently broaden the chick without distorting the face.
    lo,hi,dims,center=world_bounds(body)
    cx,cy,cz=center
    for v in body.data.vertices:
        v.co.x=cx+(v.co.x-cx)*0.97
        if v.co.y>cy:
            v.co.y=cy+(v.co.y-cy)*spec["rear_compress"]
        else:
            v.co.y=cy+(v.co.y-cy)*0.94
        v.co.z=cz+(v.co.z-cz)*spec["height_scale"]
    bpy.context.view_layer.objects.active=body
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
    lo,hi,dims,center=world_bounds(body)
    # Voxel remesh merges the image-to-3D feather flakes into a continuous soft body.
    rem=body.modifiers.new("continuous_plush_remesh","REMESH")
    rem.mode="VOXEL"; rem.voxel_size=spec["voxel"]
    rem.use_smooth_shade=True
    apply_mod(body,rem)
    sm=body.modifiers.new("soft_plush_smoothing","SMOOTH")
    sm.factor=0.32; sm.iterations=spec["smooth"]
    apply_mod(body,sm)
    dec=body.modifiers.new("mobile_decimation","DECIMATE")
    dec.ratio=spec["decimate"]
    apply_mod(body,dec)
    smooth_all(body)
    body.data.materials.clear(); body.data.materials.append(mats["body"])
    lo,hi,dims,center=world_bounds(body)
    # Build the heart disc after remeshing so its raised border remains crisp.
    face_center_z=lo.z+dims.z*0.765
    output=[body]
    make_heart_face(body,center,dims,face_center_z,spec["name"],mats,output)
    groom, sampled, groom_faces=make_down_groom(body,center,dims,face_center_z,spec["tufts"],spec["seed"],
                                                 "short_mesoptile_down_"+spec["name"],mats["down"])
    output.append(groom)
    scene=bpy.context.scene
    size=max(dims)
    setup_render(scene,output,center,size,spec["name"])
    # Export only the pet and its true 3D groom/face details.
    bpy.ops.object.select_all(action="DESELECT")
    for o in output:
        if o.name in bpy.context.scene.objects:
            o.select_set(True)
    bpy.context.view_layer.objects.active=body
    out=ROOT/(spec["name"]+".glb")
    bpy.ops.export_scene.gltf(filepath=str(out),export_format="GLB",use_selection=True,export_apply=True,
                              export_materials="EXPORT",export_cameras=False,export_lights=False,export_animations=False)
    # Independent reimport audit.
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(out))
    imported=[o for o in bpy.data.objects if o not in before and o.type=="MESH"]
    verts=sum(len(o.data.vertices) for o in imported)
    tris=sum(len(o.data.polygons) for o in imported)
    bmin=[float(min((o.matrix_world@Vector(c))[i] for o in imported for c in o.bound_box)) for i in range(3)]
    bmax=[float(max((o.matrix_world@Vector(c))[i] for o in imported for c in o.bound_box)) for i in range(3)]
    report={"variant":spec["name"],"bytes":out.stat().st_size,"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
            "mesh_objects":len(imported),"vertices":verts,"triangles":tris,"bounds":[bmin,bmax],
            "body_triangles":len(body.data.polygons),"groom_triangles":groom_faces,"groom_samples":sampled,
            "voxel_size":spec["voxel"],"smooth_iterations":spec["smooth"],"decimate_ratio":spec["decimate"],
            "face_disc":"parametric 3D heart surface with raised tube rim, layered eyes and pale horn bill",
            "release":"ART_UNAPPROVED_NO_RELEASE"}
    (ROOT/(spec["name"]+"_metrics.json")).write_text(json.dumps(report,indent=2))
    for o in imported:
        bpy.data.objects.remove(o,do_unlink=True)
    # Remove lights/camera and current variant meshes before next variant.
    for o in list(bpy.context.scene.objects):
        if o.type in {"LIGHT","CAMERA"} or o in output:
            bpy.data.objects.remove(o,do_unlink=True)
    return report

# Start from the exact Run466 Hunyuan3D-2.1 output, not a hand-built primitive body.
if not SOURCE.is_file():
    raise RuntimeError("Missing pinned Run466 Hunyuan3D-2.1 GLB")
if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!="2efb88d4a77bd0ac55040f3c6c58b21c7041944776473ebdb32c25e4a4412856":
    raise RuntimeError("Pinned Hunyuan GLB SHA-256 mismatch")
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(SOURCE))
mesh_objs=[o for o in bpy.context.scene.objects if o.type=="MESH" and len(o.data.polygons)]
if not mesh_objs:
    raise RuntimeError("No mesh in Hunyuan GLB")
bpy.ops.object.select_all(action="DESELECT")
for o in mesh_objs:o.select_set(True)
bpy.context.view_layer.objects.active=max(mesh_objs,key=lambda o:len(o.data.polygons))
bpy.ops.object.join()
source_obj=bpy.context.view_layer.objects.active
source_obj.name="Hunyuan_generated_owl_chick_shape_source"
source_obj.hide_render=True; source_obj.hide_viewport=True
source_obj.data.calc_loop_triangles()
src_lo,src_hi,src_dims,src_center=world_bounds(source_obj)
(ROOT/"source_mesh_audit.json").write_text(json.dumps({
    "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "mesh_objects":1,"vertices":len(source_obj.data.vertices),"triangles":len(source_obj.data.loop_triangles),
    "bounds_min":list(src_lo),"bounds_max":list(src_hi),"dimensions":list(src_dims),
    "source":"Hunyuan3D-2.1 public ZeroGPU output; Community License; research only"
},indent=2))
mats={
 "body":make_mat("warm_cream_plush_body",(0.955,0.928,0.855),0.94,0.10,0.28),
 "down":make_mat("ivory_mesoptile_down",(0.985,0.965,0.900),0.91,0.08,0.35),
 "face":make_mat("soft_ivory_heart_disc",(0.91,0.865,0.765),0.88,0.06,0.18),
 "rim":make_mat("warm_tan_face_rim",(0.48,0.315,0.19),0.76,0.02,0.10),
 "iris":make_mat("amber_iris",(0.17,0.085,0.035),0.32,0.0,0.05),
 "pupil":make_mat("deep_brown_pupil",(0.012,0.008,0.006),0.18,0.0,0.0),
 "highlight":make_mat("eye_catchlight",(1.0,0.98,0.90),0.12,0.0,0.0),
 "bill":make_mat("pale_horn_bill",(0.72,0.57,0.37),0.62,0.0,0.0)
}
variants=[
 {"name":"chick-v1","voxel":0.0090,"smooth":3,"decimate":0.42,"rear_compress":0.76,"height_scale":0.96,"tufts":4200,"seed":47101},
 {"name":"chick-v2","voxel":0.0070,"smooth":4,"decimate":0.36,"rear_compress":0.72,"height_scale":0.94,"tufts":5600,"seed":47102}
]
reports=[]
for spec in variants:
    reports.append(build_variant(source_obj,spec,mats))
(ROOT/"build_summary.json").write_text(json.dumps({"run":"471","source":"Run466 Hunyuan3D-2.1 generated chick mesh",
    "variants":reports,"visual_status":"PENDING_HUMAN_REVIEW","release":"NO_RELEASE",
    "limitations":["Hunyuan3D-2.1 Community License; no public/commercial release authorized here",
                  "single-view image-to-3D cannot establish unseen biological anatomy",
                  "SwiftShader browser test is not physical phone GPU certification"]},indent=2))
print(json.dumps(reports,indent=2))
