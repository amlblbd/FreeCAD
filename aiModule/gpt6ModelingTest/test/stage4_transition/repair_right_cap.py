"""Remove overlap of oppositely oriented coplanar interface caps and resew."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'right_normal_seam_fixed.brep'))
r=dict(passed=False,caps=[]);caps=[];other=[]
for ix,f in enumerate(s.Faces,1):
    b=f.BoundBox
    if isinstance(f.Surface,Part.Plane) and abs(b.ZMin-47.85)<.001 and abs(b.ZMax-47.85)<.001:
        caps.append(f);r['caps'].append(dict(face=ix,area=f.Area,normal=list(f.normalAt(0,0))))
    else:other.append(f)
r['overlaps']=[]
for i,f in enumerate(caps):
    q=f
    for j,g in enumerate(caps):
        if i==j or f.normalAt(0,0).dot(g.normalAt(0,0))>=0:continue
        overlap=f.common(g);r['overlaps'].append(dict(a=i,b=j,area=overlap.Area))
        q=q.cut(g)
    other.extend(q.Faces)
save('repair_right_cap',r)
raw=WORK/'right_cap_faces.brep';Part.makeCompound(other).exportBrep(str(raw))
for tol in [.00001,.001,.005]:
    row=dict(tolerance=tol);r.setdefault('trials',[]).append(row)
    out=WORK/'right_cap_sewn.brep'
    run=subprocess.run([kernel_executable(),str(raw),str(out),'sewonly',str(tol)],capture_output=True,text=True,timeout=180)
    row['sew']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr);save('repair_right_cap',r)
    if run.returncode:continue
    q=Part.Shape();q.read(str(out));row['shells']=len(q.Shells)
    if len(q.Shells)!=1:continue
    body=Part.makeSolid(q.Shells[0]);row['geometry']=info(body,True)
    if body.isValid() and body.isClosed() and row['geometry']['bop']=='passed':
        body.exportBrep(str(WORK/'right_cap_repaired.brep'));r['passed']=True;break
save('repair_right_cap',r)
