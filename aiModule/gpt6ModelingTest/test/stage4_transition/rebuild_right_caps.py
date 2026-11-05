"""Rebuild planar cap pcurves from their 3D outer edges before intersecting them."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'right_normal_seam_fixed.brep'));r=dict(passed=False,caps=[],trials=[]);faces=[];caps=[]
for ix,f in enumerate(s.Faces,1):
    b=f.BoundBox
    if isinstance(f.Surface,Part.Plane) and abs(b.ZMin-47.85)<.001 and abs(b.ZMax-47.85)<.001:
        fresh=[]
        for e in f.OuterWire.Edges:
            if isinstance(e.Curve,Part.BSplineCurve):
                points=e.discretize(Number=201)
                curve=Part.BSplineCurve();curve.interpolate(points);fresh.append(curve.toShape())
            else:fresh.append(e.Curve.toShape(e.FirstParameter,e.LastParameter))
        w=Part.Wire(Part.__sortEdges__(fresh))
        assert len(w.Edges)==len(fresh) and w.isClosed()
        q=Part.Face(w)
        if q.normalAt(0,0).dot(f.normalAt(0,0))<0:q.reverse()
        caps.append(q);r['caps'].append(dict(face=ix,old_area=f.Area,new_area=q.Area,old_wires=len(f.Wires),geometry=info(q,True)))
    else:faces.append(f)
for i,f in enumerate(caps):
    q=f
    for j,g in enumerate(caps):
        if i==j or f.normalAt(0,0).dot(g.normalAt(0,0))>=0:continue
        r.setdefault('overlaps',[]).append(dict(a=i,b=j,area=f.common(g).Area));q=q.cut(g)
    faces.extend(q.Faces)
raw=WORK/'right_fresh_cap_faces.brep';Part.makeCompound(faces).exportBrep(str(raw));save('rebuild_right_caps',r)
for tol in [.00001,.001,.005]:
    row=dict(tolerance=tol);r['trials'].append(row);out=WORK/'right_fresh_caps_sewn.brep'
    run=subprocess.run([kernel_executable(),str(raw),str(out),'sewonly',str(tol)],capture_output=True,text=True,timeout=180)
    row['sew']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr);save('rebuild_right_caps',r)
    if run.returncode:continue
    q=Part.Shape();q.read(str(out));row['shells']=len(q.Shells)
    if len(q.Shells)!=1:continue
    body=Part.makeSolid(q.Shells[0]);row['geometry']=info(body,True)
    if body.isValid() and body.isClosed() and row['geometry']['bop']=='passed':body.exportBrep(str(WORK/'right_caps_rebuilt.brep'));r['passed']=True;break
    save('rebuild_right_caps',r)
save('rebuild_right_caps',r)
