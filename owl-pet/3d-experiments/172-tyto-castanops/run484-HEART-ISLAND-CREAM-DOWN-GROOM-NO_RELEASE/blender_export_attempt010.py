#!/usr/bin/env python3
"""Run484 attempt 10 Blender export with cleaned front projection and fine side/rear down fibres."""
import bpy, bmesh, json, math, os, sys, numpy as np
from mathutils import Vector, Matrix
args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
if not args: raise RuntimeError("expected output directory")
OUT = os.path.abspath(args[0]); ATTEMPT = int(args[1]) if len(args) > 1 else 10; os.makedirs(OUT, exist_ok=True)
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)

def import_ply(path, name):
    bpy.ops.object.select_all(action="DESELECT")
    before = {o.name for o in bpy.data.objects}
    try: bpy.ops.wm.ply_import(filepath=path)
    except Exception as e:
        try: bpy.ops.import_mesh.ply(filepath=path)
        except Exception as e2: raise RuntimeError(f"PLY import failed: {e!r}/{e2!r}")
    made = [o for o in bpy.data.objects if o.name not in before and o.type == "MESH"]
    if len(made) != 1: raise RuntimeError(f"expected one mesh, got {[o.name for o in made]}")
    o = made[0]; o.name = name; o.data = o.data.copy(); o.data.name = name
    for p in o.data.polygons: p.use_smooth = True
    o.data.update()
    return o

def mat(name, color, rough, sheen=0.0, subsurface=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*color, 1); bs.inputs["Roughness"].default_value = rough
    for key in ("Sheen Weight", "Sheen"):
        if key in bs.inputs: bs.inputs[key].default_value = sheen; break
    for key in ("Subsurface Weight", "Subsurface"):
        if key in bs.inputs: bs.inputs[key].default_value = subsurface; break
    return m

body = import_ply(os.path.join(OUT,"sculpt-body.ply"),"juvenile-continuous-body")
down = import_ply(os.path.join(OUT,"soft-down-groom.ply"),"short-curved-mesoptile-down")
projection = json.load(open(os.path.join(OUT,"projection.json"),encoding="utf-8"))
img = bpy.data.images.load(os.path.join(OUT,"juvenile-atlas.png"),check_existing=False); img.pack()
body_mat = bpy.data.materials.new("Ivory_mesoptile_heart_disc_projection_PBR"); body_mat.use_nodes = True
nodes, links = body_mat.node_tree.nodes, body_mat.node_tree.links
bs = nodes.get("Principled BSDF"); bs.inputs["Roughness"].default_value = .94
for key in ("Sheen Weight","Sheen"):
    if key in bs.inputs: bs.inputs[key].default_value = .90; break
for key in ("Subsurface Weight","Subsurface"):
    if key in bs.inputs: bs.inputs[key].default_value = .12; break
tex = nodes.new("ShaderNodeTexImage"); tex.image = img; tex.interpolation = "Linear"
links.new(tex.outputs["Color"],bs.inputs["Base Color"])
# A very fine, low-strength procedural bump supplies short down relief without
# the dark pinprick shadows produced by thousands of narrow protruding spikes.
tc = nodes.new("ShaderNodeTexCoord")
noise = nodes.new("ShaderNodeTexNoise")
noise.inputs["Scale"].default_value = 112.0
noise.inputs["Detail"].default_value = 2.0
noise.inputs["Roughness"].default_value = 0.68
bump = nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value = 0.055
bump.inputs["Distance"].default_value = 0.006
links.new(tc.outputs["Generated"], noise.inputs["Vector"])
links.new(noise.outputs["Fac"], bump.inputs["Height"])
links.new(bump.outputs["Normal"], bs.inputs["Normal"])
body.data.materials.clear(); body.data.materials.append(body_mat)
uv = body.data.uv_layers.new(name="PhotoProjectionUV")
ys, cxs = projection["center_y"], projection["center_x"]
sx, sy, top, y0 = projection["sx"], projection["sy"], projection["top"], projection["y0"]
def clamp(x,lo=0.0,hi=1.0): return max(lo,min(hi,x))
for poly in body.data.polygons:
    for li in poly.loop_indices:
        vi = body.data.loops[li].vertex_index
        v = body.data.vertices[vi]; y = float(v.co.y)
        cx = float(np.interp(y,ys,cxs))
        px = 256.0 + (float(v.co.x)-cx)/sx
        py = top + (y0-y)/sy
        uf, vf = .5*clamp(px/512.0), 1.0-clamp(py/512.0)
        ub = .56 + .40*clamp((float(v.co.x)+.72)/1.44)
        vb = .05 + .90*clamp((y+.72)/1.58)
        # The left atlas tile is already heart-masked: cream outside the disc.
        # Project the whole front hemisphere into that tile, and send sides/rear
        # to the uniform cream tile. This avoids per-vertex UV cross-fading that
        # stretched the facial disc into a broad rectangular patch.
        front = clamp((-float(v.co.z) - 0.08) / 0.28)
        front = front * front * (3.0 - 2.0 * front)
        # Interpolate across the cream-to-photo boundary instead of switching
        # UV tiles abruptly; both atlas tiles are cream at this transition.
        uv.data[li].uv = (ub + (uf - ub) * front, vb + (vf - vb) * front)

down_mat = bpy.data.materials.new("Ivory_short_down_fibres_PBR"); down_mat.use_nodes = True
dbs = down_mat.node_tree.nodes.get("Principled BSDF"); dbs.inputs["Roughness"].default_value = .98
if "Base Color" in dbs.inputs: dbs.inputs["Base Color"].default_value = (0.975,0.952,0.900,1.0)
vc = down_mat.node_tree.nodes.new("ShaderNodeVertexColor"); vc.layer_name = "Col"
down_mat.node_tree.links.new(vc.outputs["Color"], dbs.inputs["Base Color"])
for key in ("Sheen Weight","Sheen"):
    if key in dbs.inputs: dbs.inputs[key].default_value = .95; break
down.data.materials.clear(); down.data.materials.append(down_mat)

body.data = body.data.copy(); body_before = len(body.data.polygons)
if body_before > 9000:
    mod = body.modifiers.new("Mobile_body_LOD","DECIMATE"); mod.ratio = 9000/float(body_before)
    bpy.context.view_layer.objects.active = body; body.select_set(True); bpy.ops.object.modifier_apply(modifier=mod.name)

feet_mat = mat("Warm_gray_feathered_feet",(.58,.53,.45),.86)
claw_mat = mat("Muted_horn_claws",(.31,.24,.17),.60)
def curve(name,pts,rads,material,bevel,res=3):
    c=bpy.data.curves.new(name+"_curve","CURVE"); c.dimensions="3D"; c.resolution_u=3; c.bevel_depth=bevel; c.bevel_resolution=res
    sp=c.splines.new("POLY"); sp.points.add(len(pts)-1)
    for i,(p,r) in enumerate(zip(pts,rads)): sp.points[i].co=(*p,1); sp.points[i].radius=float(r)
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o)
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.object.convert(target="MESH"); o=bpy.context.object; o.name=name
    for p in o.data.polygons: p.use_smooth=True
    o.data.materials.append(material); return o

def foot(x,side):
    curve("Soft_feather_hidden_tarsus_"+side,[(x,-.53,-.17),(x,-.575,-.235),(x,-.610,-.270)],[1.20,.88,.58],feet_mat,.018,3)
    toes=[[(x,-.605,-.270),(x-.030,-.630,-.315),(x-.052,-.660,-.365)],
          [(x,-.605,-.270),(x-.006,-.635,-.330),(x-.010,-.665,-.382)],
          [(x,-.605,-.270),(x+.030,-.630,-.315),(x+.052,-.660,-.365)],
          [(x,-.595,-.245),(x+.008,-.625,-.205),(x+.014,-.655,-.175)]]
    for i,p in enumerate(toes):
        curve("Toe_"+side+"_"+str(i+1),p,[1.0,.70,.36],feet_mat,.014,3)
        curve("Claw_"+side+"_"+str(i+1),[p[-1],(p[-1][0],p[-1][1]-.005,p[-1][2]-.009)],[.50,.03],claw_mat,.0030,2)
foot(-.19,"L"); foot(.19,"R")

# Blender's decimator/curve conversion can leave a zero-area face in an
# otherwise valid GLB. Remove only degenerate mesh faces before export.
def cleanup_degenerate_meshes():
    removed = 0
    for obj in [o for o in bpy.data.objects if o.type == "MESH"]:
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        before = len(bm.faces)
        bmesh.ops.dissolve_degenerate(bm, edges=list(bm.edges), dist=1e-6)
        bad = [f for f in bm.faces if f.calc_area() <= 1e-12]
        if bad:
            bmesh.ops.delete(bm, geom=bad, context="FACES")
        bm.to_mesh(obj.data)
        bm.free()
        obj.data.update()
        removed += before - len(obj.data.polygons)
    return removed

removed_degenerate_faces = cleanup_degenerate_meshes()

scene=bpy.context.scene; scene.render.engine="CYCLES"; scene.cycles.device="CPU"; scene.cycles.samples=48; scene.cycles.use_denoising=False
scene.render.threads_mode="FIXED"; scene.render.threads=4
scene.render.resolution_x=640; scene.render.resolution_y=640; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"; scene.render.film_transparent=False
scene.view_settings.view_transform="AgX"; scene.view_settings.look="AgX - Medium High Contrast"; scene.view_settings.exposure=-.45
scene.world.use_nodes=True; bg=scene.world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value=(.72,.68,.62,1); bg.inputs["Strength"].default_value=.68
def light(name,loc,energy,size,color):
    d=bpy.data.lights.new(name,"AREA"); d.energy=energy; d.shape="DISK"; d.size=size; d.color=color
    o=bpy.data.objects.new(name,d); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat("-Z","Y").to_euler()
light("Large_soft_key",(-3,3.8,-4),150,4.5,(1,.94,.86))
light("Warm_fill",(3.2,1.2,-2),110,4,(1,.96,.88))
light("Cream_rim",(0,2.8,3.4),85,3.5,(1,.94,.84))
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
glb=os.path.join(OUT,"tyto-castanops-juvenile-run484.glb")
bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=glb,export_format="GLB",export_apply=True,export_colors=True,export_materials="EXPORT",export_texcoords=True,export_yup=False)
stats={"run":484,"attempt":ATTEMPT,"blender_version":bpy.app.version_string,"render_engine":"Cycles CPU",
       "body_faces_before":body_before,"body_faces_after":len(body.data.polygons),"down_faces":len(down.data.polygons),
       "mesh_objects":sum(o.type=="MESH" for o in scene.objects),"glb_bytes":os.path.getsize(glb),
       "glb_path":os.path.basename(glb),"render_views":sorted(os.listdir(rd)),"release":"ART_UNAPPROVED_NO_RELEASE"}
if not os.path.isfile(glb) or os.path.getsize(glb)<10000: raise RuntimeError("GLB export failed")
with open(os.path.join(OUT,"blender-export.json"),"w") as f: json.dump(stats,f,indent=2)
print(json.dumps(stats,indent=2)); print("RUN484_ATTEMPT010_BLENDER_EXPORT_OK")
