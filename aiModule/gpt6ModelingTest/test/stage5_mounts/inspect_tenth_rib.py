import os,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
r=[]
for f in s.Faces:
 if not isinstance(f.Surface,Part.Plane):continue
 n=f.normalAt(0,0);c=f.CenterOfMass
 if (abs(abs(n.z)-1)<1e-6 and min(abs(c.z-116.061537),abs(c.z-117.061537))<.001) or (abs(abs(n.z)-.810475)<.001 and 110<c.z<150):
  pts=[v.Point for v in f.Vertexes]
  r.append(dict(area=f.Area,center=list(c),normal=list(n),wires=len(f.Wires),bounds=[[min(getattr(p,k) for p in pts),max(getattr(p,k) for p in pts)] for k in ['x','y','z']]))
(H/'work/tenth_rib_classification.json').write_text(json.dumps(r,indent=2))
