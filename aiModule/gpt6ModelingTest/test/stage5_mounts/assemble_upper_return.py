import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'assemble_upper_return.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),bop='passed')
gate=json.loads((H/'validation_upper_pad.json').read_text());local=json.loads((W/'build_upper_return_local.json').read_text())
assert gate['passed'] and local['passed'];assert sha(H/gate['file'])==gate['sha256'];assert sha(H/local['file'])==local['sha256']
r.update(input_sha256=gate['sha256'],local_sha256=local['sha256']);save()
d=A.openDocument(str(H/gate['file']));o=UpperReturn.create(d,d.UpperAsymmetricMount);d.recompute()
f=d.addObject('PartDesign::FeaturePython','ShellWithUpperReturn');MountUnion.Union(f);f.Base=d.ShellWithUpperPad;f.Tool=o;d.recompute()
r['assembly']=check(f.Shape);save()
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_upper_return.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithUpperReturn.Shape)
r['keyholes']={}
for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']:
    seat=d.getObject(name);assert seat is not None
    point=A.Vector(seat.DatumX.Value,seat.DatumY.Value+1.25,seat.DatumZ.Value+seat.HoleHeight.Value)
    r['keyholes'][name]=not d.ShellWithUpperReturn.Shape.isInside(point,1e-7,True)
assert all(r['keyholes'].values())
r['post_roots']={}
for name in ['ForwardPost','UpperForwardPost']:
    p=d.getObject(name);assert p is not None
    r['post_roots'][name]=d.ShellWithUpperReturn.Shape.isInside(A.Vector(p.DatumX.Value,p.DatumY.Value+1.25,p.DatumZ.Value),1e-7,True)
assert all(r['post_roots'].values())
A.closeDocument(d.Name);r.update(passed=True,file=target.name,sha256=sha(target));save()
