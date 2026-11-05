import os,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work'
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
faces=[];front=[]
for f in s.Faces:
    pts=[v.Point for v in f.Vertexes]
    if pts and all(115<p.x<153 and -22<p.y<23 and 410<p.z<436 for p in pts):
        faces.append(f)
        if isinstance(f.Surface,Part.Plane) and abs(f.normalAt(0,0).y)>.999:
            front.append(dict(center=list(f.CenterOfMass),area=f.Area,vertices=[list(v.Point) for v in f.Vertexes],wires=len(f.Wires)))
c=Part.makeCompound(faces);c.exportBrep(str(W/'typical_reference.brep'))
lines=[[list(p) for p in e.discretize(Deflection=.05)] for e in c.Edges]
(W/'typical_reference.json').write_text(json.dumps(dict(faces=len(faces),front=front,lines=lines),indent=2))
