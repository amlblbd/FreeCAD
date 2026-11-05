import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperPad,UpperPost,UpperReturn
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'build_upper_return_local.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),volume=s.Volume,bop='passed')
gate=json.loads((H/'validation_upper_pad.json').read_text());assert gate['passed']
local=gate['local_validation'];assert sha(H/local['file'])==local['sha256']
d=A.openDocument(str(H/local['file']));o=UpperReturn.create(d,d.UpperAsymmetricMount);d.recompute();r['return']=check(o.Shape)
orig=o.Shape.Volume;o.WidthScale=1.05;d.recompute();r['parameter_trial']=check(o.Shape);assert o.Shape.Volume>orig;o.WidthScale=1.;d.recompute()
r['contact_volume']=o.Shape.common(d.UpperSeatWithPad.Shape).Volume;save();assert r['contact_volume']>.1
f=d.addObject('PartDesign::FeaturePython','UpperSeatWithReturn');MountUnion.Union(f);f.Base=d.UpperSeatWithPad;f.Tool=o;d.recompute();r['local']=check(f.Shape)
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
faces=[f for f in s.Faces if f.Vertexes and all(66<v.Point.x<72 and -10<v.Point.y<-6 and 524.8<v.Point.z<530.4 for v in f.Vertexes)]
ref=Part.makeCompound(faces)
lines=lambda s:[[list(p) for p in e.discretize(Deflection=.04)] for e in s.Edges]
(W/'upper_return_comparison.json').write_text(json.dumps(dict(reference=lines(ref),model=lines(o.Shape))))
r['reference_probe']=s.isInside(A.Vector(69,-8.5,526.3),1e-7,True);assert r['reference_probe']
assert o.Shape.isInside(A.Vector(69,-8.5,526.3),1e-7,True)
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_upper_return_local.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['local_reload']=check(d.UpperSeatWithReturn.Shape);A.closeDocument(d.Name);r['local_sha256']=sha(target);save()
r.update(passed=True,file=target.name,sha256=sha(target));save()
