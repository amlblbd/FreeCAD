import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib,TopDetailsUnion
proof=json.loads((H/'validation_top_details.json').read_text());p=H/proof['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==proof['sha256']
ref=Part.Shape();ref.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'));d=A.openDocument(str(p));model=d.ShellWithTopDetails.Shape
r=dict(file=p.name,sha256=proof['sha256'],holes=[],zones=[])
for name in ['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']:
 o=d.getObject(name);x=o.DatumX.Value;z=o.DatumZ.Value+o.HoleHeight.Value;y=o.DatumY.Value
 candidates=[]
 for f in ref.Faces:
  if not isinstance(f.Surface,Part.Cylinder):continue
  c=f.Surface.Center;axis=f.Surface.Axis
  if abs(axis.y)>.999 and abs(c.x-x)<1 and abs(c.z-z)<1 and abs(f.CenterOfMass.y-y)<5:
   candidates.append(dict(center_x=c.x,center_z=c.z,radius=f.Surface.Radius,center_error=((c.x-x)**2+(c.z-z)**2)**.5,radius_error=abs(f.Surface.Radius-o.HoleRadius.Value)))
 r['holes'].append(dict(name=name,model_center=[x,z],model_radius=o.HoleRadius.Value,reference_candidates=candidates))
 (H/'stage5_reference_review.json').write_text(json.dumps(r,indent=2))
# Two substantial planar faces per height band; inward probe, checked against reference first.
for lo,hi in [(0,100),(100,200),(200,300),(300,400),(400,500),(500,580),(580,610)]:
 selected=sorted([f for f in ref.Faces if isinstance(f.Surface,Part.Plane) and lo<=f.CenterOfMass.z<hi and f.Area>30],key=lambda f:-f.Area)
 probes=[]
 for f in selected:
  q=f.CenterOfMass-f.normalAt(0,0)*.3
  if not ref.isInside(q,1e-6,False):continue
  probes.append(dict(point=list(q),reference_face_area=f.Area,in_model=model.isInside(q,1e-6,False)))
  if len(probes)==2:break
 r['zones'].append(dict(z_band=[lo,hi],probes=probes));(H/'stage5_reference_review.json').write_text(json.dumps(r,indent=2))
A.closeDocument(d.Name);r['completed']=True;r['scope']='Sparse interior material sampling and cylindrical keyhole comparison; not exhaustive geometry acceptance';(H/'stage5_reference_review.json').write_text(json.dumps(r,indent=2))
