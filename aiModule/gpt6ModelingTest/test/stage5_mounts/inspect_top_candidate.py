import os,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'));shell=Part.Shape();shell.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
r=[]
for f in s.Faces:
 c=f.CenterOfMass
 if not isinstance(f.Surface,Part.Plane) or not 588<c.z<596:continue
 n=f.normalAt(0,0)
 if abs(n.z)<.9:continue
 pts=[v.Point for v in f.Vertexes]
 r.append(dict(area=f.Area,center=list(c),normal=list(n),wires=len(f.Wires),bounds=[[min(getattr(p,k) for p in pts),max(getattr(p,k) for p in pts)] for k in ['x','y','z']],shell_distance=f.distToShape(shell)[0]))
(H/'top_candidate_survey.json').write_text(json.dumps(r,indent=2))
