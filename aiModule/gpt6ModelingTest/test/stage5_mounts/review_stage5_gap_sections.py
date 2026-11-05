import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib,TopDetailsUnion
proof=json.loads((H/'validation_top_details.json').read_text());p=H/proof['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==proof['sha256']
ref=Part.Shape();ref.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'));d=A.openDocument(str(p));model=d.ShellWithTopDetails.Shape
r=dict(completed=False,file=p.name,sha256=proof['sha256'],sections=[])
for z in [145.938786,180.,230.,276.178517]:
 probes=[]
 for x in [0.,70.,130.]:
  line=Part.makeLine(A.Vector(x,-35,z),A.Vector(x,40,z))
  material=ref.common(line)
  for edge in material.Edges:
   if edge.Length<.2:continue
   q=edge.valueAt((edge.FirstParameter+edge.LastParameter)/2)
   if not ref.isInside(q,1e-6,False):continue
   inside=model.isInside(q,1e-6,False)
   probes.append(dict(point=list(q),reference_interval_length=edge.Length,in_model=inside,distance_to_model=0 if inside else model.distToShape(Part.Vertex(q))[0]))
 r['sections'].append(dict(z=z,probes=probes));(H/'stage5_gap_sections.json').write_text(json.dumps(r,indent=2))
A.closeDocument(d.Name);assert hashlib.sha256(p.read_bytes()).hexdigest()==proof['sha256']
r['completed']=True;r['scope']='Sparse Y-ray interval midpoints in previously unsampled height bands; not exhaustive deviation measurement'
assert all(section['probes'] for section in r['sections'])
(H/'stage5_gap_sections.json').write_text(json.dumps(r,indent=2))
