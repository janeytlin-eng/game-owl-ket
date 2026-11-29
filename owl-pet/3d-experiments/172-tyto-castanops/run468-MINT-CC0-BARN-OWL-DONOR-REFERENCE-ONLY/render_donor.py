import bpy,json,hashlib
from pathlib import Path
from mathutils import Vector
from math import radians,sin,cos
root=Path("qa-out/run468")
model=root/"mint-barn-owl-cc0.glb"
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(model))
meshes=[o for o in bpy.context.scene.objects if o.type=="MESH" and len(o.data.polygons)]
if not meshes: raise RuntimeError("No donor mesh imported")
bounds=[o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
lo=Vector((min(v[i] for v in bounds) for i in range(3))); hi=Vector((max(v[i] for v in bounds) for i in range(3)))
center=(lo+hi)/2; dims=hi-lo; size=max(dims)
scene=bpy.context.scene; scene.render.engine="CYCLES"; scene.cycles.samples=32; scene.cycles.use_denoising=False
scene.render.resolution_x=768; scene.render.resolution_y=768; scene.render.resolution_percentage=100
scene.world.color=(0.23,0.23,0.23)
def area(name,xyz,power,scale):
    d=bpy.data.lights.new(name,type="AREA"); d.energy=power; d.shape="DISK"; d.size=scale*size
    o=bpy.data.objects.new(name,d); scene.collection.objects.link(o); o.location=center+Vector(xyz)*size
    o.rotation_euler=(center-o.location).to_track_quat("-Z","Y").to_euler()
area("soft_key",(-2.5,3.2,3.0),520,4.5); area("soft_fill",(2.8,1.2,-2.5),260,3.5)
cd=bpy.data.cameras.new("RUN468_Y_UP_CAMERA"); cam=bpy.data.objects.new("RUN468_Y_UP_CAMERA",cd); scene.collection.objects.link(cam); scene.camera=cam
cd.type="ORTHO"; cd.ortho_scale=1.45*size
views=[("front",0),("quarter",45),("side",90),("back",180)]
for name,deg in views:
    a=radians(deg); cam.location=center+Vector((4*sin(a),1.35,4*cos(a)))*size
    cam.rotation_euler=(center-cam.location).to_track_quat("-Z","Y").to_euler()
    scene.render.filepath=str(root/f"run468_{name}.png"); bpy.ops.render.render(write_still=True)
out=root/"mint-barn-owl-roundtrip.glb"
bpy.ops.export_scene.gltf(filepath=str(out),export_format="GLB")
report={"blender":bpy.app.version_string,"mesh_objects":len(meshes),"vertices":sum(len(o.data.vertices) for o in meshes),
        "triangles":sum(len(o.data.polygons) for o in meshes),"bounds_min":list(lo),"bounds_max":list(hi),
        "dimensions":list(dims),"rendered_views":[x[0] for x in views],"roundtrip_bytes":out.stat().st_size,
        "roundtrip_sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
        "materials":[m.name for m in bpy.data.materials],"texture_images":[i.name for i in bpy.data.images]}
(root/"blender-donor-metrics.json").write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
