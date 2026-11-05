import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib,TopDetailsUnion
proof=json.loads((H/'validation_top_details.json').read_text());p=H/proof['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==proof['sha256']
ref=Part.Shape();ref.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'));d=A.openDocument(str(p));model=d.ShellWithTopDetails.Shape
r=dict(holes=[])
for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']:
 o=d.getObject(name);x=o.DatumX.Value;z=o.DatumZ.Value+o.HoleHeight.Value;y=o.DatumY.Value;candidates=[]
 for e in ref.Edges:
  try:curve=e.Curve
  except Exception:continue
  if not isinstance(curve,Part.Circle):continue
  c=e.Curve.Center
  if abs(c.x-x)<1 and abs(c.z-z)<1 and abs(c.y-y)<5:
   candidates.append(dict(center=list(c),radius=e.Curve.Radius,center_xz_error=((c.x-x)**2+(c.z-z)**2)**.5,radius_error=abs(e.Curve.Radius-o.HoleRadius.Value)))
 r['holes'].append(dict(name=name,reference_arcs=candidates))
q=A.Vector(27.558782762214822,4.58546536891101,308.97297027314505)
r['middle_probe_distance']=model.distToShape(Part.Vertex(q))[0]
r['middle_inward_trials']=[dict(dx=dx,inside=model.isInside(q+A.Vector(dx,0,0),1e-6,False)) for dx in [-.1,-.25,-.5,-1]]
A.closeDocument(d.Name);(H/'stage5_reference_followup.json').write_text(json.dumps(r,indent=2))
