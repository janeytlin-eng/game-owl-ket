import numpy as np, trimesh, vtk, json, hashlib, time
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
from pathlib import Path
P=Path(__file__).parent; rng=np.random.default_rng(172455)
# A material coupon, not an owl. Curved surface with branched tapered ribbon barbs.
V=[];F=[];C=[]
def ribbon(points,width,color):
    p=np.array(points); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]
    s=np.cross(t,[0,0,1]); s/=np.maximum(np.linalg.norm(s,axis=1)[:,None],1e-8)
    w=width*(np.sin(np.linspace(.16,np.pi-.015,len(p)))**.7)
    k=len(V); V.extend(np.stack((p-s*w[:,None],p+s*w[:,None]),1).reshape(-1,3)); C.extend([color]*len(p)*2)
    for j in range(len(p)-1):
        a=k+2*j; F.extend([(a,a+1,a+2),(a+1,a+3,a+2)])
for i in range(1550):
    x,y=rng.uniform(-.8,.8,2); z=.18*(1-x*x-y*y); root=np.array([x,y,z]); ang=rng.uniform(0,2*np.pi); d=np.array([np.cos(ang),np.sin(ang),0]); q=np.array([-d[1],d[0],0]); L=rng.uniform(.035,.11)
    # Flexible stem; 6 paired barbs fan from a shared shaft, not uniformly random fibers.
    def stem(t):return root+d*(L*.70*t*t)+np.array([0,0,L*(t-.25*t*t)])
    base=np.array([222,205,177])+rng.normal(0,8,3); base=np.clip(base,0,255).astype(int)
    ribbon([stem(t) for t in np.linspace(0,1,6)],.00065,base)
    for u in np.linspace(.15,.88,6):
        for sign in [-1,1]:
            a=stem(u); b=L*(.29*(1-u)+.09)*sign*q; pts=[a+d*(L*.21*t)+b*t+np.array([0,0,L*.20*t-L*.14*t*t]) for t in np.linspace(0,1,5)]
            ribbon(pts,.00105,base)
v=np.asarray(V,np.float32); f=np.asarray(F,np.int64); c=np.asarray(C,np.uint8)
mesh=trimesh.Trimesh(v,f,vertex_colors=c,process=False); mesh.export(P/'coupon.glb'); loaded=trimesh.load(P/'coupon.glb',force='mesh')
poly=vtk.vtkPolyData(); pts=vtk.vtkPoints(); pts.SetData(numpy_to_vtk(v,deep=True)); poly.SetPoints(pts)
cells=vtk.vtkCellArray(); cells.SetCells(len(f),numpy_to_vtkIdTypeArray(np.column_stack([np.full(len(f),3),f]).ravel(),deep=True)); poly.SetPolys(cells); poly.GetPointData().SetScalars(numpy_to_vtk(c,deep=True))
mapper=vtk.vtkPolyDataMapper(); mapper.SetInputData(poly); actor=vtk.vtkActor(); actor.SetMapper(mapper); actor.GetProperty().SetAmbient(.47); actor.GetProperty().SetDiffuse(.53)
ren=vtk.vtkRenderer();ren.SetBackground(.19,.23,.26);ren.AddActor(actor);win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(ren);win.SetSize(560,560)
cam=ren.GetActiveCamera();cam.SetFocalPoint(0,0,.1);cam.SetViewUp(0,1,0);cam.ParallelProjectionOn();cam.SetParallelScale(.94)
results=[]
for name,position in [('top',(0,0,3)),('oblique',(0,-2,2)),('side',(0,-3,.40))]:
    cam.SetPosition(*position);ren.ResetCameraClippingRange();t=time.perf_counter();win.Render();elapsed=(time.perf_counter()-t)*1000
    w=vtk.vtkWindowToImageFilter();w.SetInput(win);w.Update();writer=vtk.vtkPNGWriter();writer.SetInputConnection(w.GetOutputPort());file=P/(name+'.png');writer.SetFileName(str(file));writer.Write();results.append([name,round(elapsed,1),hashlib.sha256(file.read_bytes()).hexdigest()])
print(json.dumps(dict(vertices=len(v),triangles=len(f),loaded_faces=len(loaded.faces),glb_bytes=(P/'coupon.glb').stat().st_size,glb_sha256=hashlib.sha256((P/'coupon.glb').read_bytes()).hexdigest(),degenerate=int((mesh.area_faces<1e-12).sum()),views=results),indent=2))
