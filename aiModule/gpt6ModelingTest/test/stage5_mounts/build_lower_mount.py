"""Rebuild the third seat from spatial measurements, preserving two-seat baseline."""
import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H));import MountFeature
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'build_lower_mount.json').write_text(json.dumps(r,indent=2))
def check(s):
    try:s.check(True);bop='passed'
    except Exception as e:bop=str(e)
    return dict(valid=s.isValid(),closed=s.isClosed(),solids=len(s.Solids),faces=len(s.Faces),bop=bop)
def good(q):return q['valid'] and q['closed'] and q['solids']==1 and q['bop']=='passed'
gate=json.loads((H/'validation_middle.json').read_text());source=H/gate['file']
assert gate['passed'] and sha(source)==gate['sha256']
r['input_sha256']=sha(source);r['module_sha256']=sha(H/'MountFeature.py');save()
body=Part.Shape();body.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
ref=Part.Shape();ref.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
fronts=[f for f in ref.Faces if isinstance(f.Surface,Part.Plane) and abs(f.normalAt(0,0).y)>.999 and -115<f.CenterOfMass.x<-85 and 48<f.CenterOfMass.z<68 and -14<f.CenterOfMass.y<-9]
assert len(fronts)==2,'Ambiguous lower seat identification'
front=min(fronts,key=lambda f:f.CenterOfMass.y);b=front.BoundBox
x,y,z=(b.XMin+b.XMax)/2,b.YMin,b.ZMin
samples=[]
for dx in [-13.,0.,13.]:
    for dz in [1.,9.,19.]:
        q=body.section(Part.makeLine(A.Vector(x+dx,-25,z+dz),A.Vector(x+dx,40,z+dz)))
        ys=sorted(v.Point.y for v in q.Vertexes)
        assert len(ys)==2,'Expected two shell intersections'
        samples.append(dict(dx=dx,dz=dz-8.2,inner=ys[0],outer=ys[1]))
rows=[[1.,q['dx'],q['dz']] for q in samples]
matrix=[[sum(row[i]*row[j] for row in rows) for j in range(3)]+[sum(row[i]*q['inner'] for row,q in zip(rows,samples))] for i in range(3)]
for i in range(3):
    scale=matrix[i][i];matrix[i]=[v/scale for v in matrix[i]]
    for j in range(3):
        if i!=j:
            scale=matrix[j][i];matrix[j]=[a-scale*b for a,b in zip(matrix[j],matrix[i])]
c,sx,sz=[row[3] for row in matrix]
res=[q['inner']-(c+sx*q['dx']+sz*q['dz']) for q in samples]
overlap=.5+max(res)
for q in samples:
    rear=c+sx*q['dx']+sz*q['dz']+overlap
    q.update(rear=rear,overlap=rear-q['inner'],outer_clearance=q['outer']-rear)
r.update(datum=[x,y,z],plane=dict(depth=c-y,slope_x=sx,slope_z=sz,overlap=overlap,max_fit_residual=max(abs(v) for v in res)),shell_samples=samples);save()
assert min(q['outer_clearance'] for q in samples)>.2,'Datum plane would break through shell'
d=A.openDocument(str(source))
o=d.addObject('PartDesign::FeaturePython','LowerMount');MountFeature.Mount(o)
for name,value in dict(DatumX=x,DatumY=y,DatumZ=z,FrontWidth=b.XLength,FrontHeight=b.ZLength,Depth=c-y,RootSlopeX=sx,RootSlopeZ=sz,RootOverlap=overlap).items():setattr(o,name,value)
o.Label='Lower keyhole mounting seat - parametric';d.recompute()
r.update(datum=[x,y,z],plane=dict(depth=c-y,slope_x=sx,slope_z=sz,overlap=overlap,max_fit_residual=max(abs(v) for v in res)),shell_samples=samples,local=check(o.Shape));save();assert good(r['local'])
for name,point,inside in [('hole',(x,y+1.25,z+8.2),False),('mouth',(x,y+1.25,z+.5),False),('left_plate',(x-6.3,y+1.25,z+8),True),('right_plate',(x+6.3,y+1.25,z+8),True)]:
    actual=o.Shape.isInside(A.Vector(*point),1e-7,True)
    r.setdefault('material',{})[name]=dict(expected=inside,actual=actual);assert actual==inside
volume=o.Shape.Volume;o.Wall=2.8;d.recompute();r['wall_trial']=check(o.Shape);r['wall_volume_change']=o.Shape.Volume-volume
assert good(r['wall_trial']) and abs(r['wall_volume_change'])>1
o.Wall=2.5;d.recompute()
r['contact_volume']=sum(abs(s.Volume) for s in body.common(o.Shape).Solids);assert r['contact_volume']>0;save()
faces=[f for f in ref.Faces if f.Vertexes and all(-121<v.Point.x<-78 and -22<v.Point.y<25 and 47<v.Point.z<75 for v in f.Vertexes)]
reference=d.addObject('Part::Feature','LowerReference');reference.Shape=Part.makeCompound(faces);reference.Label='Lower reference - comparison only'
lines=lambda s:[[list(p) for p in e.discretize(Deflection=.05)] for e in s.Edges]
(W/'lower_comparison.json').write_text(json.dumps(dict(reference=lines(reference.Shape),model=lines(o.Shape))))
d.ShellWithTwoMounts.Shape.exportBrep(str(W/'lower_base.brep'));o.Shape.exportBrep(str(W/'lower_local.brep'));save()
import MountUnion
f=d.addObject('PartDesign::FeaturePython','ShellWithThreeMounts');MountUnion.Union(f);f.Base=d.ShellWithTwoMounts;f.Tool=o
f.Label='Stage 5 - three parametric mounting seats';d.recompute();r['assembly']=check(f.Shape);save();assert good(r['assembly'])
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_three_mounts.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithThreeMounts.Shape)
r['passed']=good(r['reload']);r['file']=target.name;r['sha256']=sha(target);save();A.closeDocument(d.Name)
