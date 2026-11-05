import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib,TopDetailsUnion
proof=json.loads((H/'validation_top_details.json').read_text());p=H/proof['file'];sha=lambda:hashlib.sha256(p.read_bytes()).hexdigest();assert proof['passed'] and sha()==proof['sha256']
d=A.openDocument(str(p));r=dict(passed=False,file=p.name,sha256=sha(),features=[],trials=[])
for o in d.Objects:
 if not hasattr(o,'Shape') or o.Shape.isNull():continue
 if hasattr(o,'Thickness') or hasattr(o,'HoleHeight'):
  entry=dict(name=o.Name,valid=o.Shape.isValid(),solids=len(o.Shape.Solids),parameters={})
  for n in ['DatumX','DatumY','DatumZ','Thickness','Wall','HoleHeight','ConnectionAllowance']:
   if hasattr(o,n):entry['parameters'][n]=float(getattr(o,n))
  r['features'].append(entry);assert entry['valid'] and entry['solids']==1
# Exercise isolated copies: avoid changing the delivered assembly or triggering all downstream fusions.
for name in ['TypicalTransverseRib','VerticalRib','LeftTopPlate1','RightTopPlate3']:
 source=d.getObject(name);assert source is not None
 t=A.newDocument('ParameterTrial');o=t.addObject('PartDesign::FeaturePython','Trial')
 if name=='VerticalRib':VerticalRib.Rib(o)
 else:TransverseRib.Rib(o)
 for n in ['DatumX','DatumY','DatumZ','Thickness','ConnectionAllowance','Outline']:setattr(o,n,getattr(source,n))
 t.recompute();v=o.Shape.Volume;bb=o.Shape.BoundBox;o.Thickness=1.2;t.recompute();o.Shape.check(True);assert abs(o.Shape.Volume/v-1.2)<1e-6
 o.Thickness=1;o.DatumX=source.DatumX.Value+2;t.recompute();assert abs(o.Shape.BoundBox.XMin-bb.XMin-2)<1e-6;assert o.Shape.isValid()
 r['trials'].append(dict(name=name,thickness_1_to_1_2=True,datum_x_shift_2=True));A.closeDocument(t.Name)
r['final_shape']=dict(valid=d.ShellWithTopDetails.Shape.isValid(),solids=len(d.ShellWithTopDetails.Shape.Solids),closed=d.ShellWithTopDetails.Shape.isClosed())
A.closeDocument(d.Name);assert sha()==proof['sha256'];r['passed']=True;r['scope']='Stored dimensions and isolated parameter trials; not a full assembly parameter sweep or full reference accuracy check'
(H/'stage5_parameter_review.json').write_text(json.dumps(r,indent=2))
