import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import TopDetailsUnion
import ObliqueRib,ObliqueTransition,VerticalRib,TopRib
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'assemble_top_details.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),bop='passed')
gate=json.loads((H/'validation_top_rib.json').read_text());assert gate['passed'];assert sha(H/gate['file'])==gate['sha256']
assert json.loads((H/'top_details_connection_validation.json').read_text())['passed']
r['input_sha256']=gate['sha256'];save()
local=A.openDocument(str(H/'B_pillar_stage5_top_details_connected.FCStd'));d=A.openDocument(str(H/gate['file']));plates=[]
for source in local.Objects:
 if 'TopPlate' not in source.Name:continue
 o=d.addObject('PartDesign::FeaturePython',source.Name);TransverseRib.Rib(o)
 for attr in ['DatumX','DatumY','DatumZ','Thickness','ConnectionAllowance','Outline']:setattr(o,attr,getattr(source,attr))
 plates.append(o)
assert len(plates)==6;d.recompute();A.closeDocument(local.Name)
f=d.addObject('PartDesign::FeaturePython','ShellWithTopDetails');TopDetailsUnion.Union(f);f.Base=d.ShellWithTopRib;f.Tools=plates;d.recompute()
r['assembly']=check(f.Shape);save()
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_top_details.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithTopDetails.Shape)
r['keyholes']={}
for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']:
    seat=d.getObject(name);assert seat is not None
    point=A.Vector(seat.DatumX.Value,seat.DatumY.Value+1.25,seat.DatumZ.Value+seat.HoleHeight.Value)
    r['keyholes'][name]=not d.ShellWithTopDetails.Shape.isInside(point,1e-7,True)
assert all(r['keyholes'].values())
r['post_roots']={}
for name in ['ForwardPost','UpperForwardPost']:
    p=d.getObject(name);assert p is not None
    r['post_roots'][name]=d.ShellWithTopDetails.Shape.isInside(A.Vector(p.DatumX.Value,p.DatumY.Value+1.25,p.DatumZ.Value),1e-7,True)
assert all(r['post_roots'].values())
r['repaired_probes']=[d.ShellWithTopDetails.Shape.isInside(A.Vector(*p),1e-6,False) for feature in json.loads((H/'top_detail_audit.json').read_text())['features'] for p in feature['missing']]
assert len(r['repaired_probes'])==14 and all(r['repaired_probes'])
A.closeDocument(d.Name);r.update(passed=True,file=target.name,sha256=sha(target));save()
