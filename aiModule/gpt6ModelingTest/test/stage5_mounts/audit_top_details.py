import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
d=A.openDocument(str(H/'B_pillar_stage5_top_rib.FCStd'));m=d.ShellWithTopRib.Shape
r=dict(scope='Interior point audit of paired small horizontal top-side features',features=[])
for side,xrange,zs in [('left',(15,28),[588.438786,591.638786,593.438786]),('right',(191,203),[588.138786,591.638786,593.138786])]:
 for z in zs:
  pts=[]
  for x in ([19,23] if side=='left' else [195,199]):
   for y in [-18,-12]:
    p=A.Vector(x,y,z+.5)
    if s.isInside(p,1e-6,False):pts.append(dict(point=list(p),in_model=m.isInside(p,1e-6,False)))
  r['features'].append(dict(side=side,z=z,reference_samples=len(pts),covered=sum(p['in_model'] for p in pts),missing=[p['point'] for p in pts if not p['in_model']]))
 (H/'top_detail_audit.json').write_text(json.dumps(r,indent=2))
A.closeDocument(d.Name)
(H/'top_detail_audit.json').write_text(json.dumps(r,indent=2))
