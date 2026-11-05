import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib,TopDetailsUnion
proof=json.loads((H/'validation_parameter_entry.json').read_text());source=H/proof['file'];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();assert proof['passed'] and sha(source)==proof['sha256']
for name in list(A.listDocuments()):A.closeDocument(name)
d=A.openDocument(str(source));mapping={e['alias']:e for e in json.loads((H/'parameter_map.json').read_text())['inputs']}
r=dict(passed=False,source=source.name,source_sha256=proof['sha256'],mode='Three cumulative edits, full assembly check after each; final saved/reopened',steps=[])
def save():(H/'parameter_assembly_trials.json').write_text(json.dumps(r,indent=2))
def setvalue(alias,value):d.Parameters.set(mapping[alias]['cell'],'='+format(value,'.15g')+' mm')
def check():
 s=d.ShellWithTopDetails.Shape;s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
 assert not any('Invalid' in str(o.State) for o in d.Objects)
 for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']:
  o=d.getObject(name);assert not s.isInside(A.Vector(o.DatumX.Value,o.DatumY.Value+1.25,o.DatumZ.Value+o.HoleHeight.Value),1e-7,True)
 for name in ['ForwardPost','UpperForwardPost']:
  o=d.getObject(name);assert s.isInside(A.Vector(o.DatumX.Value,o.DatumY.Value+1.25,o.DatumZ.Value),1e-7,True)
 return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),keyholes=True,post_roots=True)
save()
seat=d.UpperAsymmetricMount;q=A.Vector(seat.DatumX.Value+4.65,seat.DatumY.Value+1.25,seat.DatumZ.Value+seat.HoleHeight.Value)
assert seat.Shape.isInside(q,1e-7,False)
setvalue('UpperAsymmetricMount_HoleDiameter',9.4);d.recompute();assert abs(seat.HoleRadius.Value-4.7)<1e-8
assert not seat.Shape.isInside(q,1e-7,True) and not d.ShellWithTopDetails.Shape.isInside(q,1e-7,True)
r['steps'].append(dict(edit='UpperAsymmetricMount_HoleDiameter',before=9.2,after=9.4,radial_material_removed=True,assembly=check()));save()
v=d.TopTransverseRib.Shape.Volume;setvalue('TopTransverseRib_Thickness',1.2);d.recompute();assert abs(d.TopTransverseRib.Thickness.Value-1.2)<1e-8;assert abs(d.TopTransverseRib.Shape.Volume/v-1.2)<1e-6
contact=d.Stage4EngineeringShell.Shape.common(d.TopTransverseRib.Shape).Volume;assert contact>.01
r['steps'].append(dict(edit='TopTransverseRib_Thickness',before=1,after=1.2,volume_ratio=d.TopTransverseRib.Shape.Volume/v,shell_contact=contact,assembly=check()));save()
names=['UpperAsymmetricMount','UpperForwardPost','UpperFrontPad','UpperRightReturn'];old={n:d.getObject(n).DatumZ.Value for n in names};setvalue('UpperAsymmetricMount_DatumZ',old['UpperAsymmetricMount']+.2);d.recompute()
for n in names:assert abs(d.getObject(n).DatumZ.Value-old[n]-.2)<1e-8
contact=d.Stage4EngineeringShell.Shape.common(seat.Shape).Volume;assert contact>.01
r['steps'].append(dict(edit='UpperAsymmetricMount_DatumZ',before=old['UpperAsymmetricMount'],after=seat.DatumZ.Value,followers=names,shell_contact=contact,assembly=check()));save()
p=H/'B_pillar_parameter_trial.FCStd';d.saveAs(str(p));A.closeDocument(d.Name);d=A.openDocument(str(p));d.recompute();r['reload']=check()
assert abs(d.UpperAsymmetricMount.HoleRadius.Value-4.7)<1e-8 and abs(d.TopTransverseRib.Thickness.Value-1.2)<1e-8
assert abs(d.UpperAsymmetricMount.DatumZ.Value-old['UpperAsymmetricMount']-.2)<1e-8
A.closeDocument(d.Name);assert sha(source)==proof['sha256'];r.update(passed=True,file=p.name,sha256=sha(p));save()
