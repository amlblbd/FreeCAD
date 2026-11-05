import os,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
r=[]
for x in [38,48,61,73,82]:
    for z in [525,540,555,560]:
        line=Part.makeLine(A.Vector(x,-10,z),A.Vector(x,50,z))
        ys=sorted(v.Point.y for v in s.section(line).Vertexes)
        r.append(dict(x=x,z=z,y=ys))
(H/'work/upper_root.json').write_text(json.dumps(r,indent=2))
