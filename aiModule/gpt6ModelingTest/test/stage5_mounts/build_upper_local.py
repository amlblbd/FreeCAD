import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import UpperMount,AsymmetricMount
r=dict(passed=False)
def save():(W/'build_upper_local.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),volume=s.Volume,bop='passed')
body=Part.Shape();body.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
d=A.newDocument('UpperMountLocal');shell=d.addObject('Part::Feature','SupportShell');shell.Shape=body
o=UpperMount.create(d,shell);d.recompute();r['local']=check(o.Shape);save()
x,y,z=o.DatumX.Value,o.DatumY.Value,o.DatumZ.Value
checks=[('keyhole',0,9.2,False),('mouth',0,.5,False),('post_interface',o.CrossX.Value,o.CrossHeight.Value,False),('auxiliary',-9,2,False),('left_material',-14,10,True),('right_material',6,10,True)]
r['material']={}
for name,dx,dz,expected in checks:
    actual=o.Shape.isInside(A.Vector(x+dx,y+1.25,z+dz),1e-7,True);r['material'][name]=dict(expected=expected,actual=actual);assert actual==expected
r['contact_volume']=body.common(o.Shape).Volume;assert r['contact_volume']>1
r['root_vertices_inside_shell']=[body.isInside(v.Point,1e-6,True) for v in o.Shape.Vertexes if v.Point.y>10]
assert r['root_vertices_inside_shell'] and all(r['root_vertices_inside_shell'])
vol=o.Shape.Volume;o.Wall=2.8;d.recompute();r['wall_trial']=check(o.Shape);r['volume_change']=o.Shape.Volume-vol;assert abs(r['volume_change'])>1;o.Wall=2.5;d.recompute();save()
ref=Part.Shape();ref.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
front=[f for f in ref.Faces if f.Vertexes and all(abs(v.Point.y-y)<.002 for v in f.Vertexes) and 300<f.Area<450 and abs(f.CenterOfMass.z-(z+13))<3 and abs(f.CenterOfMass.x-x)<10];assert len(front)==1
f=d.addObject('Part::Feature','UpperFrontReference');f.Shape=front[0]
lines=lambda s:[[list(p) for p in e.discretize(Number=20)] for e in s.Edges]
(W/'upper_comparison.json').write_text(json.dumps(dict(reference=lines(front[0]),model=lines(o.Shape))))
# Compare reference front face to the translated lower reference front face.
lower=[f for f in ref.Faces if f.Vertexes and all(abs(v.Point.y+13.716769)<.002 for v in f.Vertexes) and 300<f.Area<450 and abs(f.CenterOfMass.z-63.6)<3 and abs(f.CenterOfMass.x-134.31256)<10];assert len(lower)==1
q=lower[0].copy();q.translate(A.Vector(-73,5,474.3))
r['reference_family_max_vertex_distance']=max(Part.Vertex(v.Point).distToShape(q)[0] for v in front[0].Vertexes);assert r['reference_family_max_vertex_distance']<.1
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if o.ViewObject:o.ViewObject.Visibility=True
target=H/'B_pillar_stage5_upper_local.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.UpperAsymmetricMount.Shape)
r.update(passed=True,file=target.name,sha256=hashlib.sha256(target.read_bytes()).hexdigest());save();A.closeDocument(d.Name)
