import bpy, json, math, hashlib
from pathlib import Path
from mathutils import Vector

ROOT=Path("qa-out/run474")
ROOT.mkdir(parents=True,exist_ok=True)
reports=[]

def bounds(objects):
    pts=[o.matrix_world @ Vector(c) for o in objects for c in o.bound_box]
    lo=Vector(tuple(min(p[i] for p in pts) for i in range(3)))
    hi=Vector(tuple(max(p[i] for p in pts) for i in range(3)))
    return lo,hi,hi-lo,(lo+hi)*0.5

def area(scene,name,loc,target,power,size):
    ld=bpy.data.lights.new(name,"AREA"); ld.energy=power; ld.shape="DISK"; ld.size=size
    ob=bpy.data.objects.new(name,ld); scene.collection.objects.link(ob); ob.location=loc
    ob.rotation_euler=(target-ob.location).to_track_quat("-Z","Y").to_euler()

def render_variant(path,variant):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path))
    meshes=[o for o in bpy.context.scene.objects if o.type=="MESH"]
    if not meshes: raise RuntimeError("No mesh objects imported from "+str(path))
    lo,hi,dims,center=bounds(meshes)
    size=max(dims)
    tris=sum(len(o.data.polygons) for o in meshes)
    verts=sum(len(o.data.vertices) for o in meshes)
    mats={m.name for o in meshes for m in o.data.materials if m}
    uv_layers=sum(len(o.data.uv_layers) for o in meshes)
    smooth_faces=sum(sum(1 for p in o.data.polygons if p.use_smooth) for o in meshes)
    scene=bpy.context.scene
    scene.render.engine="CYCLES"
    scene.cycles.samples=32
    scene.cycles.use_denoising=False
    scene.render.resolution_x=768; scene.render.resolution_y=768; scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"
    scene.render.film_transparent=False
    scene.view_settings.view_transform="Standard"
    scene.view_settings.look="Medium High Contrast"
    scene.view_settings.exposure=0
    scene.view_settings.gamma=1
    world=bpy.data.worlds.new("run474_world"); world.use_nodes=True
    world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.22,0.21,0.20,1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value=0.8
    scene.world=world
    area(scene,"soft_key",center+Vector((-2.8,-3.8,3.0))*size,center,650,3.2*size)
    area(scene,"soft_fill",center+Vector((3.2,-1.2,-1.6))*size,center,280,3.0*size)
    area(scene,"rim",center+Vector((0,3.0,2.2))*size,center,320,2.6*size)
    cd=bpy.data.cameras.new("run474_camera"); cam=bpy.data.objects.new("run474_camera",cd); scene.collection.objects.link(cam); scene.camera=cam
    cd.type="ORTHO"; cd.ortho_scale=max(size*1.62,0.1)
    views=[("front",Vector((0,-3.5,0.30))),("quarter",Vector((2.6,-3.5,0.30))),("side",Vector((3.8,0,0.30))),("back",Vector((0,3.5,0.30)))]
    for name,direction in views:
        cam.location=center+direction*size
        cam.rotation_euler=(center-cam.location).to_track_quat("-Z","Y").to_euler()
        scene.render.filepath=str(ROOT/(variant+"_"+name+".png"))
        bpy.ops.render.render(write_still=True)
    report={
      "variant":variant,"source_bytes":path.stat().st_size,
      "source_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
      "vertices":verts,"triangles":tris,"mesh_objects":len(meshes),
      "materials":len(mats),"material_names":sorted(mats),
      "uv_layers":uv_layers,"smooth_faces":smooth_faces,
      "embedded_images":len([i for i in bpy.data.images if i.source=="FILE"]),
      "bounds_min":[float(x) for x in lo],"bounds_max":[float(x) for x in hi],
      "dimensions":[float(x) for x in dims],
      "renders":[variant+"_"+n+".png" for n,_ in views]
    }
    reports.append(report)
    print(json.dumps(report,indent=2),flush=True)

for variant in ["sf3d-v1","sf3d-v2"]:
    p=ROOT/(variant+".glb")
    if p.exists() and p.stat().st_size>1024:
        render_variant(p,variant)
    else:
        print("SKIP missing",p,flush=True)
(ROOT/"blender-render-audit.json").write_text(json.dumps(reports,indent=2),encoding="utf-8")
