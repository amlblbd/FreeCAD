import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,UpperPost,UpperPad
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'build_upper_pad_local.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),volume=s.Volume,bop='passed')
gate=json.loads((H/'validation_upper_post.json').read_text());assert gate['passed']
local=gate['local_validation'];assert sha(H/local['file'])==local['sha256']
d=A.openDocument(str(H/local['file']));o=UpperPad.create(d,d.UpperAsymmetricMount);d.recompute();r['pad']=check(o.Shape)
orig=o.Shape.Volume;o.Projection=2;d.recompute();r['parameter_trial']=check(o.Shape);assert o.Shape.Volume>orig;o.Projection=1.5;d.recompute()
r['contact_volume']=o.Shape.common(d.UpperSeatWithPost.Shape).Volume;save();assert r['contact_volume']>.1
f=d.addObject('PartDesign::FeaturePython','UpperSeatWithPad');MountUnion.Union(f);f.Base=d.UpperSeatWithPost;f.Tool=o;d.recompute();r['local']=check(f.Shape)
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
faces=[f for f in s.Faces if f.Vertexes and all(50<v.Point.x<56.5 and -10.3<v.Point.y<-8.7 and 524.5<v.Point.z<531 for v in f.Vertexes)]
ref=Part.makeCompound(faces)
lines=lambda s:[[list(p) for p in e.discretize(Deflection=.04)] for e in s.Edges]
(W/'upper_pad_comparison.json').write_text(json.dumps(dict(reference=lines(ref),model=lines(o.Shape))))
front=[f for f in faces if all(abs(v.Point.y+10.216769)<1e-6 for v in f.Vertexes) and 5<f.Area<5.5];assert len(front)==1
lower=[f for f in s.Faces if f.Vertexes and all(abs(v.Point.y+15.216769)<1e-6 and 125<v.Point.x<129 and 50<v.Point.z<55 for v in f.Vertexes) and 5<f.Area<5.5];assert len(lower)==1
q=lower[0].copy();q.translate(A.Vector(-73,5,474.3))
r['reference_front_family_vertex_distance']=max(Part.Vertex(v.Point).distToShape(q)[0] for v in front[0].Vertexes);assert r['reference_front_family_vertex_distance']<.01
r['reference_probe']=s.isInside(A.Vector(53,-9.8,526.3),1e-7,True);assert r['reference_probe']
assert o.Shape.isInside(A.Vector(53,-9.8,526.3),1e-7,True)
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_upper_pad_local.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['local_reload']=check(d.UpperSeatWithPad.Shape);A.closeDocument(d.Name);r['local_sha256']=sha(target);save()
r.update(passed=True,file=target.name,sha256=sha(target));save()
