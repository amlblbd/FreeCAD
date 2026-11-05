import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import ObliqueRib,ObliqueTransition,VerticalRib,TopRib
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'assemble_top_rib.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),bop='passed')
gate=json.loads((H/'validation_vertical_rib.json').read_text());assert gate['passed'];assert sha(H/gate['file'])==gate['sha256']
local=json.loads((W/'build_top_rib_local.json').read_text());assert local['passed'];assert sha(H/local['file'])==local['sha256']
assert json.loads((W/'top_rib_connection.json').read_text())['passed']
r['input_sha256']=gate['sha256'];save()
d=A.openDocument(str(H/gate['file']));o=TopRib.create(d,json.loads((H/'top_rib_profile.json').read_text()));d.recompute()
f=d.addObject('PartDesign::FeaturePython','ShellWithTopRib');MountUnion.Union(f);f.Base=d.ShellWithVerticalRib;f.Tool=o;d.recompute()
r['assembly']=check(f.Shape);save()
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_top_rib.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithTopRib.Shape)
r['keyholes']={}
for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']:
    seat=d.getObject(name);assert seat is not None
    point=A.Vector(seat.DatumX.Value,seat.DatumY.Value+1.25,seat.DatumZ.Value+seat.HoleHeight.Value)
    r['keyholes'][name]=not d.ShellWithTopRib.Shape.isInside(point,1e-7,True)
assert all(r['keyholes'].values())
r['post_roots']={}
for name in ['ForwardPost','UpperForwardPost']:
    p=d.getObject(name);assert p is not None
    r['post_roots'][name]=d.ShellWithTopRib.Shape.isInside(A.Vector(p.DatumX.Value,p.DatumY.Value+1.25,p.DatumZ.Value),1e-7,True)
assert all(r['post_roots'].values())
A.closeDocument(d.Name);r.update(passed=True,file=target.name,sha256=sha(target));save()
