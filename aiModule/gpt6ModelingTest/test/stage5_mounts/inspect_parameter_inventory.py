import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib,TopDetailsUnion
proof=json.loads((H/'validation_top_details.json').read_text());p=H/proof['file'];sha=lambda:hashlib.sha256(p.read_bytes()).hexdigest();assert proof['passed'] and sha()==proof['sha256']
d=A.openDocument(str(p));r=[]
for o in d.Objects:
 item=dict(name=o.Name,type=o.TypeId,expressions=[list(e) for e in getattr(o,'ExpressionEngine',[])],properties={})
 for n in o.PropertiesList:
  if n in ['Shape','Placement','Label','Label2','ExpressionEngine'] or n.startswith('_'):continue
  typ=o.getTypeIdOfProperty(n)
  if typ in ['App::PropertyLength','App::PropertyDistance','App::PropertyAngle','App::PropertyFloat']:item['properties'][n]=str(getattr(o,n))
 r.append(item)
(H/'parameter_inventory.json').write_text(json.dumps(r,indent=2));A.closeDocument(d.Name)
