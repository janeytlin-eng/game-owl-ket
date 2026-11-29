#!/usr/bin/env python3
"""Run482 attempt-002: closed source-silhouette loft and conformal juvenile face."""
import argparse,hashlib,json,math
from pathlib import Path
import numpy as np,trimesh
from PIL import Image
from scipy.ndimage import gaussian_filter,gaussian_filter1d,zoom
from skimage.measure import marching_cubes
SEED=482
RNG=np.random.default_rng(SEED)

def heart_polygon():
 t=np.linspace(0,2*np.pi,160,endpoint=False); x=16*np.sin(t)**3
 y=13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)
 x=x/16*.425; y=(y-(y.min()+y.max())*.5)/(y.max()-y.min())*.80+.31
 return np.stack([x,y],axis=1).astype(np.float32)

def polygon_sd(x,y,poly):
 x=np.asarray(x,dtype=np.float32); y=np.asarray(y,dtype=np.float32)
 dist=np.full(x.shape,np.inf,np.float32); inside=np.zeros(x.shape,bool)
 for i in range(len(poly)):
  x1,y1=poly[i]; x2,y2=poly[(i+1)%len(poly)]; vx,vy=x2-x1,y2-y1
  t=np.clip(((x-x1)*vx+(y-y1)*vy)/(vx*vx+vy*vy+1e-12),0,1)
  dx=x-(x1+t*vx); dy=y-(y1+t*vy); dist=np.minimum(dist,np.sqrt(dx*dx+dy*dy))
  inside^=((y1>y)!=(y2>y))&(x<(vx*(y-y1)/(vy+1e-12)+x1))
 return np.where(inside,-dist,dist).astype(np.float32)

def silhouette(path):
 im=Image.open(path).convert("RGBA"); alpha=np.asarray(im)[:,:,3]; mask=alpha>16
 rows=np.where(mask.any(axis=1))[0]
 if len(rows)==0: raise RuntimeError("empty source alpha")
 top=max(int(rows.min()),20); bottom=min(int(rows.max()),418)
 if bottom-top<200: raise RuntimeError("silhouette crop too short")
 ids=np.arange(top,bottom+1); left=np.zeros(len(ids),np.float32); right=left.copy(); valid=[]
 for i,y in enumerate(ids):
  xx=np.where(mask[y])[0]
  if len(xx)>=3: left[i],right[i]=xx.min(),xx.max(); valid.append(i)
 if len(valid)<100: raise RuntimeError("too few silhouette rows")
 valid=np.asarray(valid); all_i=np.arange(len(ids))
 left=gaussian_filter1d(np.interp(all_i,valid,left[valid]),5)
 right=gaussian_filter1d(np.interp(all_i,valid,right[valid]),5)
 center=gaussian_filter1d((left+right)*.5,7); half=gaussian_filter1d((right-left)*.5,7)
 sx=.72/max(float(half.max()),1); sy=1.58/(bottom-top)
 ym=.86-(ids-top)*sy; order=np.argsort(ym)
 return {"y":ym[order].astype(np.float32),"w":np.maximum(half*sx,.002)[order].astype(np.float32),
 "cx":((center-256)*sx)[order].astype(np.float32),"crop":[top,bottom],"size":list(im.size),
 "fraction":float(np.count_nonzero(mask)/mask.size),"sha":hashlib.sha256(Path(path).read_bytes()).hexdigest()}

def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--out",required=True); ap.add_argument("--source",required=True); a=ap.parse_args()
 out=Path(a.out); out.mkdir(parents=True,exist_ok=True); s=silhouette(a.source)
 nx,ny,nz=144,164,120; xmin,xmax,ymin,ymax,zmin,zmax=-.82,.82,-.84,.96,-.68,.68
 xs=np.linspace(xmin,xmax,nx,dtype=np.float32); ys=np.linspace(ymin,ymax,ny,dtype=np.float32); zs=np.linspace(zmin,zmax,nz,dtype=np.float32)
 py0,py1=float(s["y"][0]),float(s["y"][-1])
 t=np.clip((ys-py0)/(py1-py0),0,1); taper=np.sqrt(np.maximum(np.sin(np.pi*t),0))
 wy=np.maximum(np.interp(ys,s["y"],s["w"],left=.002,right=.002)*taper,.002).astype(np.float32)
 cy=np.interp(ys,s["y"],s["cx"],left=0,right=0).astype(np.float32); depth=np.maximum(wy*.79,.002)
 X=xs[:,None,None]; Y=ys[None,:,None]; Z=zs[None,None,:]
 W=wy[None,:,None]; D=depth[None,:,None]; C=cy[None,:,None]
 radial=np.sqrt(((X-C)/W)**2+(Z/D)**2)
 field=((radial-1)*np.minimum(W,D)).astype(np.float32)
 vertical=np.maximum(py0-Y,Y-py1).astype(np.float32)
 field=np.maximum(field,vertical)
 coarse=RNG.normal(0,1,(22,26,20)).astype(np.float32)
 noise=zoom(coarse,(nx/22,ny/26,nz/20),order=3)[:nx,:ny,:nz]
 noise=gaussian_filter(noise,(1.1,1.25,1.0)); noise/=max(float(noise.std()),1e-6)
 cap=np.clip((Y-py0)/.04,0,1)*np.clip((py1-Y)/.04,0,1)
 field+=(.0024*noise*np.clip(1-np.abs(field)/.075,0,1)*cap).astype(np.float32)
 dx,dy,dz=xs[1]-xs[0],ys[1]-ys[0],zs[1]-zs[0]
 v,f,_,_=marching_cubes(field,0,spacing=(dx,dy,dz),allow_degenerate=False)
 v=(v+np.array([xmin,ymin,zmin],np.float32)).astype(np.float32); f=f.astype(np.int32)
 heart=heart_polygon(); sd=polygon_sd(v[:,0],v[:,1],heart)
 front=np.clip((-v[:,2]-.10)/.24,0,1); inside=(sd<0)&(front>.25); edge=np.exp(-((sd/.020)**2))*front
 grain=.006*np.sin(v[:,0]*43+v[:,1]*17)*np.cos(v[:,1]*31-v[:,2]*13)
 back=np.clip((v[:,2]-.06)/.60,0,1)*.012
 col=np.column_stack([.945-back+grain,.902-back*.75+grain*.72,.825-back*.50+grain*.48])
 col[inside]=[.905,.825,.715]; ring=np.array([.735,.605,.455])
 col=col*(1-edge[:,None]*.72)+ring[None,:]*(edge[:,None]*.72)
 rgba=np.column_stack([np.clip(col*255,0,255).astype(np.uint8),np.full(len(v),255,np.uint8)])
 body=trimesh.Trimesh(vertices=v,faces=f,vertex_colors=rgba,process=False); body.fix_normals()
 if not body.is_watertight: trimesh.repair.fill_holes(body)
 components=len(body.split(only_watertight=False))
 if not body.is_watertight or components!=1:
  raise RuntimeError(f"body topology failed before Blender: watertight={body.is_watertight}, components={components}")
 body.export(out/"sculpt-body.ply")

 def front_z(x,y):
  w=float(np.interp(y,ys,wy)); c=float(np.interp(y,ys,cy)); d=max(w*.79,.002)
  q=max(1-((x-c)/max(w,.002))**2,.02)
  return -d*math.sqrt(q)
 eyes=[]
 for side,x in (("L",-.175),("R",.175)):
  eyes.append({"side":side,"x":x,"y":.405,"z_surface":front_z(x,.405)})
 bill={"start_z":front_z(0,.245),"mid_z":front_z(0,.205),"tip_z":front_z(0,.145)}
 anchors={"eyes":eyes,"bill":bill}
 (out/"facial-anchors.json").write_text(json.dumps(anchors,indent=2))

 probs=body.area_faces/max(float(body.area_faces.sum()),1e-12); selected=[]; normals=[]; wanted=2200
 for _ in range(12):
  if len(selected)>=wanted: break
  ids=RNG.choice(len(f),wanted*2,replace=True,p=probs); tri=v[f[ids]]
  r1=np.sqrt(RNG.random(len(ids))); r2=RNG.random(len(ids))
  pts=(1-r1)[:,None]*tri[:,0]+(r1*(1-r2))[:,None]*tri[:,1]+(r1*r2)[:,None]*tri[:,2]
  ns=body.face_normals[ids]; sd0=polygon_sd(pts[:,0],pts[:,1],heart)
  keep=~(((sd0<.038)&(pts[:,2]<-.10))|((pts[:,2]<-.22)&(pts[:,1]>.25)&(np.abs(np.abs(pts[:,0])-.175)<.095)))
  for p,n in zip(pts[keep],ns[keep]):
   selected.append(p); normals.append(n)
   if len(selected)>=wanted: break
 if len(selected)<wanted: raise RuntimeError(f"only sampled {len(selected)} down fibres")
 hv=[]; hf=[]; hc=[]; sides=4
 for p,n in zip(selected,normals):
  n=n/max(np.linalg.norm(n),1e-8); down=np.array([0.,-1.,0.])
  tangent=down-np.dot(down,n)*n; raw=RNG.normal(size=3); tangent+=.12*(raw-np.dot(raw,n)*n)
  direction=tangent*.70+n*.58; direction/=max(np.linalg.norm(direction),1e-8)
  length=float(RNG.uniform(.022,.041)); width=float(RNG.uniform(.0018,.0028))
  centers=[p+n*.001,p+direction*(length*.52)+n*.006,p+direction*length+n*.002]
  radii=[width,width*.62,width*.025]; aa=np.cross(direction,n)
  if np.linalg.norm(aa)<1e-6: aa=np.cross(direction,np.array([1.,0.,0.]))
  aa/=max(np.linalg.norm(aa),1e-8); bb=np.cross(direction,aa); start=len(hv); warm=float(RNG.uniform(-.006,.006))
  for ri,(center,radius) in enumerate(zip(centers,radii)):
   for k in range(sides):
    ang=2*math.pi*k/sides; pos=center+radius*(math.cos(ang)*aa+math.sin(ang)*bb); hv.append(pos.tolist())
    shade=(.975+warm-.006*ri,.940+warm*.7-.006*ri,.870+warm*.5-.005*ri)
    hc.append([int(np.clip(c*255,0,255)) for c in shade]+[255])
  for ri in range(2):
   a0=start+ri*sides; b0=start+(ri+1)*sides
   for k in range(sides):
    kn=(k+1)%sides; hf.extend([[a0+k,a0+kn,b0+kn],[a0+k,b0+kn,b0+k]])
 hair=trimesh.Trimesh(vertices=np.asarray(hv,np.float32),faces=np.asarray(hf,np.int32),vertex_colors=np.asarray(hc,np.uint8),process=False)
 hair.export(out/"soft-down-groom.ply")
 stats={"run":482,"attempt":2,"method":"alpha-silhouette cross-section loft + conformal heart face + 2200 curved down fibres",
 "provider":"local CPU / Blender / NumPy / SciPy / scikit-image; no paid endpoint","seed":SEED,"source_sha256":s["sha"],
 "source_size":s["size"],"source_crop_rows":s["crop"],"source_foreground_fraction":s["fraction"],
 "depth_to_width_ratio":.79,"heart_face":"conformal colour/feather-edge region on continuous body",
 "down_strands":len(selected),"down_sides":sides,"body_vertices":len(body.vertices),"body_triangles":len(body.faces),
 "body_watertight":bool(body.is_watertight),"body_components":components,"body_winding_consistent":bool(body.is_winding_consistent),
 "down_vertices":len(hair.vertices),"down_triangles":len(hair.faces),"facial_anchors":anchors,
 "release":"ART_UNAPPROVED_NO_RELEASE"}
 (out/"sculpt-stats.json").write_text(json.dumps(stats,indent=2)); print(json.dumps(stats,indent=2))
if __name__=="__main__": main()
