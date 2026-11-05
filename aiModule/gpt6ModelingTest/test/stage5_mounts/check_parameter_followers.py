import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib,TopDetailsUnion
trial=json.loads((H/'parameter_assembly_trials.json').read_text());assert trial['passed']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(H/trial['source'])==trial['source_sha256'] and sha(H/trial['file'])==trial['sha256']
a=A.openDocument(str(H/trial['source']));b=A.openDocument(str(H/trial['file']));r=dict(passed=False,followers=[])
for name in ['UpperAsymmetricMount','UpperForwardPost','UpperFrontPad','UpperRightReturn']:
 s=a.getObject(name).Shape;t=b.getObject(name).Shape
 delta=t.BoundBox.ZMin-s.BoundBox.ZMin;delta2=t.BoundBox.ZMax-s.BoundBox.ZMax
 assert abs(delta-.2)<1e-6 and abs(delta2-.2)<1e-6
 assert abs(t.BoundBox.XMin-s.BoundBox.XMin)<1e-6 and abs(t.BoundBox.YMin-s.BoundBox.YMin)<1e-6
 r['followers'].append(dict(name=name,z_min_delta=delta,z_max_delta=delta2))
for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','VerticalRib']:
 assert abs(a.getObject(name).Shape.Volume-b.getObject(name).Shape.Volume)<1e-6
A.closeDocument(a.Name);A.closeDocument(b.Name);r['passed']=True;r['trial_sha256']=trial['sha256'];(H/'parameter_follower_validation.json').write_text(json.dumps(r,indent=2))
