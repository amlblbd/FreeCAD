import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'build_pad.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),volume=s.Volume,bop='passed')
gate=json.loads((H/'validation_post.json').read_text());assert gate['passed']
local=gate['local_validation'];assert sha(H/local['file'])==local['sha256']
d=A.openDocument(str(H/local['file']));o=LowerPad.create(d,d.AsymmetricMount);d.recompute();r['pad']=check(o.Shape)
orig=o.Shape.Volume;o.Projection=2;d.recompute();r['parameter_trial']=check(o.Shape);assert o.Shape.Volume>orig;o.Projection=1.5;d.recompute()
r['contact_volume']=o.Shape.common(d.SeatWithPost.Shape).Volume;save();assert r['contact_volume']>.1
f=d.addObject('PartDesign::FeaturePython','SeatWithPad');MountUnion.Union(f);f.Base=d.SeatWithPost;f.Tool=o;d.recompute();r['local']=check(f.Shape)
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
faces=[f for f in s.Faces if f.Vertexes and all(123<v.Point.x<129 and -15.3<v.Point.y<-13.7 and 50.5<v.Point.z<56 for v in f.Vertexes)]
ref=Part.makeCompound(faces)
lines=lambda s:[[list(p) for p in e.discretize(Deflection=.04)] for e in s.Edges]
(W/'pad_comparison.json').write_text(json.dumps(dict(reference=lines(ref),model=lines(o.Shape))))
r['reference_probe']=s.isInside(A.Vector(126,-14.8,52),1e-7,True);assert r['reference_probe']
assert o.Shape.isInside(A.Vector(126,-14.8,52),1e-7,True)
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_pad_local.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['local_reload']=check(d.SeatWithPad.Shape);A.closeDocument(d.Name);r['local_sha256']=sha(target);save()
assert sha(H/gate['file'])==gate['sha256'];r['input_sha256']=gate['sha256']
d=A.openDocument(str(H/gate['file']));o=LowerPad.create(d,d.AsymmetricMount);d.recompute()
f=d.addObject('PartDesign::FeaturePython','ShellWithPad');MountUnion.Union(f);f.Base=d.ShellWithPost;f.Tool=o;d.recompute();r['assembly']=check(f.Shape);save()
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_lower_pad.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithPad.Shape)
seat=d.AsymmetricMount;r['keyhole_clear']=not d.ShellWithPad.Shape.isInside(A.Vector(seat.DatumX.Value,seat.DatumY.Value+1.25,seat.DatumZ.Value+seat.HoleHeight.Value),1e-7,True);assert r['keyhole_clear']
A.closeDocument(d.Name);r.update(passed=True,file=target.name,sha256=sha(target));save()
