import os,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work'
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
fronts=[f for f in s.Faces if isinstance(f.Surface,Part.Plane) and abs(f.normalAt(0,0).y)>.999 and 115<f.CenterOfMass.x<145 and 55<f.CenterOfMass.z<80 and -14<f.CenterOfMass.y<-13]
assert len(fronts)==1
f=fronts[0];out=dict(center=list(f.CenterOfMass),wires=[])
for w in f.Wires:
    out['wires'].append(dict(outer=w.isSame(f.OuterWire),edges=[dict(type=type(e.Curve).__name__,length=e.Length,points=[list(p) for p in e.discretize(Number=5)]) for e in w.Edges]))
faces=[q for q in s.Faces if q.Vertexes and all(105<v.Point.x<155 and -36<v.Point.y<28 and 49<v.Point.z<87 for v in q.Vertexes)]
ref=Part.makeCompound(faces);ref.exportBrep(str(W/'asymmetric_reference.brep'))
out['lines']=[[list(p) for p in e.discretize(Deflection=.08)] for e in ref.Edges]
(W/'asymmetric_reference.json').write_text(json.dumps(out,indent=2))
