#!/usr/bin/env python3
"""Run483 Blender export with front-photo UV projection and mobile LOD."""
import bpy, json, math, os, sys, numpy as np
from mathutils import Vector, Matrix
args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
if not args: raise RuntimeError("expected output directory")
OUT = os.path.abspath(args[0]); ATTEMPT = int(args[1]) if len(args) > 1 else 1; os.makedirs(OUT, exist_ok=True)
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
bs = nodes.get("Principled BSDF"); bs.inputs["Roughness"].default_value = .97
for key in ("Sheen Weight","Sheen"):
    if key in bs.inputs: bs.inputs[key].default_value = .90; break
for key in ("Subsurface Weight","Subsurface"):
    if key in bs.inputs: bs.inputs[key].default_value = .12; break
tex = nodes.new("ShaderNodeTexImage"); tex.image = img; tex.interpolation = "Linear"
links.new(tex.outputs["Color"],bs.inputs["Base Color"])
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
        ub = .70 + .12*clamp((float(v.co.x)+.72)/1.44)
        vb = .20 + .60*clamp((y+.72)/1.58)
        # Only the heart-shaped facial disc receives the source photograph.
        # Outside it, including all side and rear surfaces, use the cream coat atlas.
        xn = float(v.co.x) / projection["face_rx"]
        yn = (y - projection["face_cy"]) / projection["face_ry"]
        hq = xn*xn + yn*yn - 1.0
        hf = hq**3 - xn*xn*yn**3
        gx = 6.0*xn*hq*hq - 2.0*xn*yn**3
        gy = 6.0*yn*hq*hq - 3.0*xn*xn*yn*yn
        hd = hf / max(math.sqrt((gx/projection["face_rx"])**2 + (gy/projection["face_ry"])**2), 1e-5)
        face = clamp((0.055 - hd) / 0.11); face = face*face*(3.0-2.0*face)
        front = clamp((-float(v.normal.z) - 0.18) / 0.52); front = front*front*(3.0-2.0*front)
        photo = face * front
        w = 1.0 - photo
        uv.data[li].uv = (uf*(1-w)+ub*w,vf*(1-w)+vb*w)

down_mat = bpy.data.materials.new("Ivory_short_down_fibres_PBR"); down_mat.use_nodes = True
dbs = down_mat.node_tree.nodes.get("Principled BSDF"); dbs.inputs["Roughness"].default_value = .98
for key in ("Sheen Weight","Sheen"):
    if key in dbs.inputs: dbs.inputs[key].default_value = .95; break
attrs = getattr(down.data,"color_attributes",None); layer = attrs[0].name if attrs and len(attrs) else "Col"
vc = down_mat.node_tree.nodes.new("ShaderNodeVertexColor"); vc.layer_name = layer
down_mat.node_tree.links.new(vc.outputs["Color"],dbs.inputs["Base Color"])
down.data.materials.clear(); down.data.materials.append(down_mat)

body.data = body.data.copy(); body_before = len(body.data.polygons)
if body_before > 8500:
    mod = body.modifiers.new("Mobile_body_LOD","DECIMATE"); mod.ratio = 8500/float(body_before)
    bpy.context.view_layer.objects.active = body; body.select_set(True); bpy.ops.object.modifier_apply(modifier=mod.name)

feet_mat = mat("Warm_gray_feathered_feet",(.43,.36,.28),.78)
claw_mat = mat("Muted_horn_claws",(.17,.12,.08),.46)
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
    curve("Soft_feather_hidden_tarsus_"+side,[(x,-.60,-.17),(x,-.645,-.245),(x,-.675,-.285)],[1.20,.92,.62],feet_mat,.025,3)
    toes=[[(x,-.665,-.285),(x-.036,-.695,-.335),(x-.066,-.720,-.405)],
          [(x,-.665,-.285),(x-.008,-.704,-.355),(x-.014,-.728,-.425)],
          [(x,-.665,-.285),(x+.036,-.695,-.335),(x+.066,-.720,-.405)],
          [(x,-.665,-.255),(x+.010,-.695,-.215),(x+.018,-.720,-.185)]]
    for i,p in enumerate(toes):
        curve("Toe_"+side+"_"+str(i+1),p,[1.0,.74,.40],feet_mat,.019,3)
        curve("Claw_"+side+"_"+str(i+1),[p[-1],(p[-1][0],p[-1][1]-.008,p[-1][2]-.014)],[.60,.03],claw_mat,.0042,2)
foot(-.19,"L"); foot(.19,"R")

scene=bpy.context.scene; scene.render.engine="CYCLES"; scene.cycles.device="CPU"; scene.cycles.samples=24; scene.cycles.use_denoising=False
scene.render.threads_mode="FIXED"; scene.render.threads=4
scene.render.resolution_x=640; scene.render.resolution_y=640; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"; scene.render.film_transparent=False
scene.view_settings.view_transform="AgX"; scene.view_settings.look="AgX - Medium High Contrast"; scene.view_settings.exposure=-.45
scene.world.use_nodes=True; bg=scene.world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value=(.58,.55,.49,1); bg.inputs["Strength"].default_value=.62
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
print(json.dumps(stats,indent=2)); print("RUN483_BLENDER_EXPORT_OK")
