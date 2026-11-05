import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import ObliqueRib,ObliqueTransition
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'assemble_oblique_rib.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),bop='passed')
gate=json.loads((H/'validation_tenth_rib.json').read_text());assert gate['passed'];assert sha(H/gate['file'])==gate['sha256']
assert json.loads((H/'oblique_transition_validation.json').read_text())['passed']
r['input_sha256']=gate['sha256'];save()
local=A.openDocument(str(H/'B_pillar_stage5_oblique_transition_local.FCStd'))
d=A.openDocument(str(H/gate['file']))
o=d.addObject('PartDesign::FeaturePython','LowerObliqueRib');ObliqueRib.Rib(o);o.Outline=local.ObliqueRib.Outline;o.Placement=local.ObliqueRib.Placement;o.Thickness=1
p=d.addObject('PartDesign::FeaturePython','LowerObliqueTransition');ObliqueTransition.Transition(p);p.EndOverlap=.4;d.recompute();A.closeDocument(local.Name)
r['rib_transition_contact']=o.Shape.common(p.Shape).Volume
shell=d.Stage4EngineeringShell.Shape
r['rib_shell_contact']=shell.common(o.Shape).Volume
r['transition_previous_contact']=d.ShellWithTenRibs.Shape.common(p.Shape).Volume
assert r['rib_transition_contact']>.01 and r['transition_previous_contact']>.01
save()
f1=d.addObject('PartDesign::FeaturePython','ShellWithObliqueTransition');MountUnion.Union(f1);f1.Base=d.ShellWithTenRibs;f1.Tool=p;d.recompute();check(f1.Shape)
f=d.addObject('PartDesign::FeaturePython','ShellWithObliqueRib');MountUnion.Union(f);f.Base=f1;f.Tool=o;d.recompute()
r['assembly']=check(f.Shape);save()
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_oblique_rib.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithObliqueRib.Shape)
r['keyholes']={}
for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']:
    seat=d.getObject(name);assert seat is not None
    point=A.Vector(seat.DatumX.Value,seat.DatumY.Value+1.25,seat.DatumZ.Value+seat.HoleHeight.Value)
    r['keyholes'][name]=not d.ShellWithObliqueRib.Shape.isInside(point,1e-7,True)
assert all(r['keyholes'].values())
r['post_roots']={}
for name in ['ForwardPost','UpperForwardPost']:
    p=d.getObject(name);assert p is not None
    r['post_roots'][name]=d.ShellWithObliqueRib.Shape.isInside(A.Vector(p.DatumX.Value,p.DatumY.Value+1.25,p.DatumZ.Value),1e-7,True)
assert all(r['post_roots'].values())
A.closeDocument(d.Name);r.update(passed=True,file=target.name,sha256=sha(target));save()
