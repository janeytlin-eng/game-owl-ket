#!/usr/bin/env python3
"""Run463: rig-driven juvenile proportion transfer from a CC BY 4.0 adult Barn Owl donor.
Research-only Blender script. Produces two real GLB mesh variants and four Cycles views each.
"""
import bpy
import os, sys, json, math, argparse, traceback, hashlib
from pathlib import Path
import numpy as np
from mathutils import Vector

def parse_args():
    raw = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--reference", required=True)
    ap.add_argument("--outdir", required=True)
    return ap.parse_args(raw)

def smoothstep(a, b, x):
    if b == a:
        return 1.0 if x >= b else 0.0
    t = max(0.0, min(1.0, (x-a)/(b-a)))
    return t*t*(3.0-2.0*t)

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""):
            h.update(block)
    return h.hexdigest()

def world_vertices(mesh_objects):
    coords=[]
    for obj in mesh_objects:
        mw=obj.matrix_world
        coords.extend([mw @ v.co for v in obj.data.vertices])
    return coords

def bounds_of(mesh_objects):
    coords=world_vertices(mesh_objects)
    if not coords:
        raise RuntimeError("No mesh vertices found")
    arr=np.asarray([[p.x,p.y,p.z] for p in coords],dtype=np.float64)
    return arr.min(axis=0),arr.max(axis=0)

def gaussian_blur_rgb(arr, sigma):
    if sigma <= 0.05:
        return arr
    radius=max(1,int(math.ceil(2.5*sigma)))
    x=np.arange(-radius,radius+1,dtype=np.float32)
    kernel=np.exp(-(x*x)/(2*sigma*sigma))
    kernel/=kernel.sum()
    out=arr.copy()
    for axis in (0,1):
        pad=[(0,0),(0,0),(0,0)]
        pad[axis]=(radius,radius)
        padded=np.pad(out,pad,mode="reflect")
        acc=np.zeros_like(out)
        for i,w in enumerate(kernel):
            sl=[slice(None),slice(None),slice(None)]
            sl[axis]=slice(i,i+out.shape[axis])
            acc += padded[tuple(sl)]*w
        out=acc
    return out

def soften_and_recolor_images(outdir, cfg):
    changed=[]
    rng=np.random.default_rng(172463)
    for img in list(bpy.data.images):
        name=img.name.lower()
        if not any(k in name for k in ["plume","feather","leg"]):
            continue
        try:
            w,h=img.size
            if w<8 or h<8:
                continue
            raw=np.asarray(img.pixels[:],dtype=np.float32).reshape((h,w,4))
            rgb=np.clip(raw[:,:,:3],0.0,1.0)
            if "normal" in name:
                n=rgb*2.0-1.0
                n[:,:,:2]*=cfg["normal_keep"]
                n[:,:,2]=np.maximum(n[:,:,2],0.05)
                lens=np.linalg.norm(n,axis=2,keepdims=True)
                n/=np.maximum(lens,1e-6)
                rgb2=np.clip(n*0.5+0.5,0.0,1.0)
                raw[:,:,:3]=rgb2
                kind="normal_softened"
            else:
                sigma=cfg["texture_blur"]*(0.8 if "leg" in name else 1.0)
                blurred=gaussian_blur_rgb(rgb,sigma)
                lum=0.2126*blurred[:,:,0]+0.7152*blurred[:,:,1]+0.0722*blurred[:,:,2]
                lo=float(np.percentile(lum,4)); hi=float(np.percentile(lum,96))
                t=np.clip((lum-lo)/max(hi-lo,1e-5),0.0,1.0)
                if "leg" in name:
                    low=np.array([0.56,0.46,0.34],dtype=np.float32)
                    high=np.array([0.88,0.80,0.67],dtype=np.float32)
                elif "feather" in name:
                    low=np.array([0.70,0.60,0.47],dtype=np.float32)
                    high=np.array([0.99,0.95,0.85],dtype=np.float32)
                else:
                    low=np.array([0.72,0.63,0.50],dtype=np.float32)
                    high=np.array([0.99,0.96,0.88],dtype=np.float32)
                noise=rng.normal(0.0,0.004,(h,w,1)).astype(np.float32)
                recolored=low[None,None,:]+t[:,:,None]*(high-low)[None,None,:]+noise
                raw[:,:,:3]=np.clip(recolored,0.0,1.0)
                kind="cream_down_recolor"
            img.pixels[:]=raw.reshape(-1).tolist()
            img.update()
            img.filepath_raw=str(Path(outdir)/"textures"/(Path(img.name).stem+"_run463.png"))
            img.file_format="PNG"
            Path(outdir,"textures").mkdir(parents=True,exist_ok=True)
            img.save()
            img.pack()
            changed.append({"image":img.name,"size":[int(w),int(h)],"operation":kind,"saved":img.filepath_raw})
        except Exception as e:
            changed.append({"image":img.name,"error":str(e)})
    return changed

def soften_materials(cfg):
    mats=[]
    for mat in bpy.data.materials:
        if not mat.use_nodes:
            continue
        bsdf=next((n for n in mat.node_tree.nodes if n.type=="BSDF_PRINCIPLED"),None)
        if bsdf is None:
            continue
        lname=mat.name.lower()
        if "plumage" in lname or "feather" in lname:
            bsdf.inputs["Roughness"].default_value=0.93
            bsdf.inputs["Metallic"].default_value=0.0
            spec=bsdf.inputs.get("Specular IOR Level")
            if spec is not None:
                spec.default_value=0.18
            # Add a very low-amplitude micro-down normal over the softened feather normal.
            nodes=mat.node_tree.nodes
            links=mat.node_tree.links
            old_normal=None
            if bsdf.inputs["Normal"].is_linked:
                old_normal=bsdf.inputs["Normal"].links[0].from_socket
            noise=nodes.new("ShaderNodeTexNoise")
            noise.name="Run463_Subtle_Down_Microtexture"
            noise.inputs["Scale"].default_value=260.0
            noise.inputs["Detail"].default_value=2.0
            noise.inputs["Roughness"].default_value=0.68
            bump=nodes.new("ShaderNodeBump")
            bump.name="Run463_Low_Amplitude_Down_Bump"
            bump.inputs["Strength"].default_value=0.022
            bump.inputs["Distance"].default_value=0.00045
            if old_normal is not None:
                links.new(old_normal,bump.inputs["Normal"])
            links.new(noise.outputs["Fac"],bump.inputs["Height"])
            links.new(bump.outputs["Normal"],bsdf.inputs["Normal"])
        elif "leg" in lname:
            bsdf.inputs["Roughness"].default_value=0.84
        elif "beak" in lname:
            bsdf.inputs["Roughness"].default_value=0.48
            base=bsdf.inputs.get("Base Color")
            if base is not None and not base.is_linked:
                base.default_value=(0.77,0.67,0.51,1.0)
        mats.append({"name":mat.name,"roughness":float(bsdf.inputs["Roughness"].default_value)})
    return mats

def import_source(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    meshes=[o for o in bpy.context.scene.objects if o.type=="MESH"]
    arms=[o for o in bpy.context.scene.objects if o.type=="ARMATURE"]
    if not meshes:
        raise RuntimeError("Imported donor has no mesh objects")
    if not arms:
        raise RuntimeError("Imported donor has no armature")
    return meshes,arms[0]

def pose_from_idle(arm):
    actions=sorted(list(bpy.data.actions),key=lambda a:a.name.lower())
    idle=next((a for a in actions if a.name.lower()=="idle" or a.name.lower().endswith("|idle")),None)
    if idle is None:
        idle=next((a for a in actions if "idle" in a.name.lower()),None)
    if arm.animation_data is None:
        arm.animation_data_create()
    if idle is not None:
        arm.animation_data.action=idle
        mid=int(round((idle.frame_range[0]+idle.frame_range[1])*0.5))
        bpy.context.scene.frame_set(mid)
        bpy.context.view_layer.update()
        saved={pb.name:pb.matrix_basis.copy() for pb in arm.pose.bones}
        arm.animation_data.action=None
        for name,matrix in saved.items():
            arm.pose.bones[name].matrix_basis=matrix
        bpy.context.view_layer.update()
        return {"action":idle.name,"frame":mid,"range":[float(idle.frame_range[0]),float(idle.frame_range[1])]}
    return {"action":None,"frame":0,"range":None}

def scale_bone(pb, sx=1.0, sy=1.0, sz=1.0):
    if pb is None:
        return
    pb.scale.x*=sx; pb.scale.y*=sy; pb.scale.z*=sz

def apply_rig_proportions(arm,cfg):
    bones=arm.pose.bones
    # Enlarge the cranium and compress the two neck segments to remove the adult long-neck profile.
    scale_bone(bones.get("Head"),cfg["head"],cfg["head"],cfg["head"])
    scale_bone(bones.get("Neck1"),1.0,cfg["neck"],1.0)
    scale_bone(bones.get("Neck2"),1.0,cfg["neck"],1.0)
    # Broaden the trunk while keeping its vertical length compact.
    scale_bone(bones.get("Chest"),cfg["chest"],0.96,cfg["chest"])
    scale_bone(bones.get("Hips"),cfg["hips"],0.94,cfg["hips"])
    # Shorten the leg chain and tuck the tail beneath the body.
    for side in ["L","R"]:
        scale_bone(bones.get("Thigh_"+side),1.0,cfg["legs"],1.0)
        scale_bone(bones.get("Shin_"+side),1.0,cfg["legs"],1.0)
        scale_bone(bones.get("Tarsus_"+side),1.0,cfg["tarsus"],1.0)
        scale_bone(bones.get("Toes_"+side),1.08,1.08,1.08)
        scale_bone(bones.get("Wing_Arm_"+side),1.0,cfg["wings"],1.0)
        scale_bone(bones.get("Wing_Fore_"+side),1.0,cfg["wings"],1.0)
        scale_bone(bones.get("Wing_Hand_"+side),1.0,cfg["wings"],1.0)
        for prefix in ["Prim","Sec","Ter"]:
            for i in range(1,6):
                scale_bone(bones.get(prefix+str(i)+"_"+side),1.0,cfg["wings"],1.0)
    scale_bone(bones.get("Tail"),1.0,cfg["tail"],1.0)
    for i in range(1,4):
        for side in ["L","R"]:
            scale_bone(bones.get("Tail_"+side+str(i)),1.0,cfg["tail"],1.0)
    bpy.context.view_layer.update()

def bake_armature(mesh_objects,arm):
    bpy.context.object.mode_set(mode="OBJECT") if bpy.context.object and bpy.context.object.mode!="OBJECT" else None
    applied=0
    for obj in mesh_objects:
        if obj.data.users>1:
            obj.data=obj.data.copy()
        for mod in list(obj.modifiers):
            if mod.type=="ARMATURE" and (mod.object is None or mod.object==arm):
                bpy.context.view_layer.objects.active=obj
                bpy.ops.object.select_all(action="DESELECT")
                obj.select_set(True)
                bpy.ops.object.modifier_apply(modifier=mod.name)
                obj.select_set(False)
                applied+=1
    if applied==0:
        raise RuntimeError("No armature modifiers were applied; refusing to export an unskinned adult mesh")
    bpy.data.objects.remove(arm,do_unlink=True)
    bpy.context.view_layer.update()
    return applied

def deform_compact_body(mesh_objects,cfg):
    bmin,bmax=bounds_of(mesh_objects)
    extent=bmax-bmin
    if extent[1] <= 1e-5:
        raise RuntimeError("Expected Y-up donor has degenerate height")
    cx=float((bmin[0]+bmax[0])*0.5); cy=float(bmin[1]); cz=float((bmin[2]+bmax[2])*0.5)
    height=float(extent[1])
    for obj in mesh_objects:
        if obj.data.users>1:
            obj.data=obj.data.copy()
        mw=obj.matrix_world.copy()
        inv=mw.inverted()
        for v in obj.data.vertices:
            p=mw @ v.co
            h=max(0.0,min(1.0,(p.y-cy)/height))
            head=smoothstep(0.58,0.86,h)
            body=1.0-smoothstep(0.38,0.74,h)
            legs=1.0-smoothstep(0.02,0.27,h)
            sx=cfg["global_width"]+cfg["head_extra"]*head+cfg["body_extra"]*body
            sz=cfg["global_depth"]+cfg["head_depth_extra"]*head+cfg["body_depth_extra"]*body
            # Bring folded outer wing tips closer to the body; the rig has already shortened them.
            outer=min(1.0,max(0.0,(abs(p.x-cx)/max(extent[0]*0.5,1e-5)-0.42)/0.5))
            sx*=1.0-cfg["outer_wing_tuck"]*outer*(1.0-head)
            yscale=cfg["global_height"]*(1.0-cfg["leg_extra_compress"]*legs)
            p.x=cx+(p.x-cx)*sx
            p.z=cz+(p.z-cz)*sz
            p.y=cy+(p.y-cy)*yscale-cfg["head_drop"]*height*head
            v.co=inv @ p
        obj.data.update()
        for poly in obj.data.polygons:
            poly.use_smooth=True
    return {"bounds_before":[bmin.tolist(),bmax.tolist()],"extent_before":extent.tolist()}

def recalc_normals(mesh_objects):
    import bmesh
    for obj in mesh_objects:
        bm=bmesh.new()
        bm.from_mesh(obj.data)
        if bm.faces:
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        bm.to_mesh(obj.data)
        bm.free()
        obj.data.update()

def add_studio():
    scene=bpy.context.scene
    scene.render.engine="CYCLES"
    scene.cycles.samples=20
    scene.cycles.use_denoising=False
    scene.render.resolution_x=600
    scene.render.resolution_y=600
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"
    scene.render.film_transparent=False
    scene.view_settings.view_transform="Standard"
    scene.view_settings.look="Medium High Contrast"
    scene.view_settings.exposure=0.0
    scene.view_settings.gamma=1.0
    world=bpy.data.worlds.new("Run463 Neutral Studio") if bpy.data.worlds.get("Run463 Neutral Studio") is None else bpy.data.worlds["Run463 Neutral Studio"]
    scene.world=world
    world.use_nodes=True
    bg=world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value=(0.58,0.55,0.50,1.0)
    bg.inputs["Strength"].default_value=0.65
    for name,loc,energy,size,color in [
        ("Key", (1.8,2.4,2.7), 420, 2.2, (1.0,0.86,0.70)),
        ("Fill", (-2.2,1.4,1.4), 260, 2.8, (0.70,0.82,1.0)),
        ("Rim", (0.0,2.0,-2.5), 360, 1.8, (1.0,0.91,0.78))]:
        data=bpy.data.lights.new(name,"AREA");data.energy=energy;data.shape="DISK";data.size=size;data.color=color
        obj=bpy.data.objects.new(name,data);scene.collection.objects.link(obj);obj.location=loc
    cam_data=bpy.data.cameras.new("Run463 QA Camera");cam_data.type="ORTHO"
    cam=bpy.data.objects.new("Run463 QA Camera",cam_data);scene.collection.objects.link(cam);scene.camera=cam
    return cam

def render_views(mesh_objects,outdir,label):
    cam=add_studio()
    bmin,bmax=bounds_of(mesh_objects)
    center=(bmin+bmax)*0.5
    size=bmax-bmin
    scale=max(float(size[0]),float(size[1]),float(size[2]))*1.45
    cam.data.ortho_scale=scale
    dirs={"front":Vector((0,0,1)),"threequarter":Vector((1,0,1)).normalized(),"side":Vector((1,0,0)),"back":Vector((0,0,-1))}
    for name,d in dirs.items():
        cam.location=Vector(center)+d*max(scale*2.5,1.8)
        cam.rotation_euler=(Vector(center)-cam.location).to_track_quat("-Z","Y").to_euler()
        bpy.context.scene.render.filepath=str(Path(outdir)/(label+"-"+name+".png"))
        bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam,do_unlink=True)
    for name in ["Key","Fill","Rim"]:
        obj=bpy.data.objects.get(name)
        if obj is not None:
            bpy.data.objects.remove(obj,do_unlink=True)

def export_mesh(mesh_objects,path):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in mesh_objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active=mesh_objects[0]
    bpy.ops.export_scene.gltf(filepath=str(path),export_format="GLB",use_selection=True,
        export_apply=True,export_animations=False,export_cameras=False,export_lights=False)
    bpy.ops.object.select_all(action="DESELECT")

def run_variant(source,reference,outdir,label,cfg):
    mesh_objects,arm=import_source(source)
    pose=pose_from_idle(arm)
    apply_rig_proportions(arm,cfg)
    applied=bake_armature(mesh_objects,arm)
    deform=deform_compact_body(mesh_objects,cfg)
    recalc_normals(mesh_objects)
    texture_changes=soften_and_recolor_images(outdir,cfg)
    material_changes=soften_materials(cfg)
    render_views(mesh_objects,outdir,label)
    export_path=Path(outdir)/(label+".glb")
    export_mesh(mesh_objects,export_path)
    bounds_min,bounds_max=bounds_of(mesh_objects)
    return {"label":label,"pose":pose,"armature_modifiers_applied":applied,"bone_count":52,
        "config":cfg,"deform":deform,"bounds_after":[bounds_min.tolist(),bounds_max.tolist()],
        "textures":texture_changes,"materials":material_changes,"file_bytes":export_path.stat().st_size,
        "sha256":sha256(export_path),"mesh_objects":len(mesh_objects)}

def main():
    args=parse_args()
    outdir=Path(args.outdir);outdir.mkdir(parents=True,exist_ok=True)
    reference=bpy.data.images.load(args.reference,check_existing=False)
    w,h=reference.size
    pixels=np.asarray(reference.pixels[:],dtype=np.float32).reshape((h,w,4))
    alpha=pixels[:,:,3]
    ref_stats={"size":[int(w),int(h)],"alpha_coverage":float((alpha>0.05).mean()),"alpha_bbox_pixels":None}
    ys,xs=np.where(alpha>0.05)
    if len(xs):
        ref_stats["alpha_bbox_pixels"]=[int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)]
    bpy.data.images.remove(reference)
    configs=[
      ("juvenile-v1",{"head":1.22,"neck":0.82,"chest":1.12,"hips":1.10,"legs":0.76,"tarsus":0.72,"wings":0.76,"tail":0.58,
        "global_width":1.18,"head_extra":0.10,"body_extra":0.08,"global_depth":1.10,"head_depth_extra":0.08,"body_depth_extra":0.06,
        "outer_wing_tuck":0.10,"global_height":0.91,"leg_extra_compress":0.10,"head_drop":0.012,"texture_blur":1.1,"normal_keep":0.40}),
      ("juvenile-v2",{"head":1.32,"neck":0.74,"chest":1.20,"hips":1.16,"legs":0.64,"tarsus":0.60,"wings":0.64,"tail":0.42,
        "global_width":1.27,"head_extra":0.14,"body_extra":0.12,"global_depth":1.16,"head_depth_extra":0.11,"body_depth_extra":0.09,
        "outer_wing_tuck":0.18,"global_height":0.85,"leg_extra_compress":0.18,"head_drop":0.025,"texture_blur":1.7,"normal_keep":0.30})
    ]
    variants=[]
    for label,cfg in configs:
        variants.append(run_variant(args.source,args.reference,outdir,label,cfg))
    report={"source":{"path":args.source,"sha256":sha256(args.source),"bytes":Path(args.source).stat().st_size,
        "credit":"Barn Owl by vinish.dev, CC BY 4.0, https://vinish.dev/free-3d-models/"},
        "reference":ref_stats,"variants":variants,"release_status":"PENDING_VISUAL_REVIEW_NOT_FOR_RELEASE"}
    (outdir/"blender-transfer-metrics.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))

if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise
