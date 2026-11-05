import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_ninth_rib.json').read_text());assert r['assembly']['bop']=='passed'
def save():(W/'assemble_ninth_rib.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),bop='passed')
target=H/'B_pillar_stage5_nine_ribs.FCStd'
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithNineRibs.Shape)
r['keyholes']={}
for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']:
    seat=d.getObject(name);assert seat is not None
    point=A.Vector(seat.DatumX.Value,seat.DatumY.Value+1.25,seat.DatumZ.Value+seat.HoleHeight.Value)
    r['keyholes'][name]=not d.ShellWithNineRibs.Shape.isInside(point,1e-7,True)
assert all(r['keyholes'].values())
r['post_roots']={}
for name in ['ForwardPost','UpperForwardPost']:
    p=d.getObject(name);assert p is not None
    r['post_roots'][name]=d.ShellWithNineRibs.Shape.isInside(A.Vector(p.DatumX.Value,p.DatumY.Value+1.25,p.DatumZ.Value),1e-7,True)
assert all(r['post_roots'].values())
A.closeDocument(d.Name);r.update(passed=True,file=target.name,sha256=sha(target));save()
