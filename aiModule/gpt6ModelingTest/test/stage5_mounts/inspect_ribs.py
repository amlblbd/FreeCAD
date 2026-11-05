import os,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work'
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
faces=[f for f in s.Faces if isinstance(f.Surface,Part.Plane) and f.Area>800 and abs(abs(f.normalAt(0,0).z)-1)<1e-6 and f.CenterOfMass.z>100]
r=dict(candidates=[dict(z=f.CenterOfMass.z,area=f.Area,wires=len(f.Wires)) for f in faces])
f=next(f for f in faces if abs(f.CenterOfMass.z-336.638786)<.001)
r['typical']=dict(z=f.CenterOfMass.z,edges=[dict(length=e.Length,points=[[p.x,p.y] for p in e.discretize(Number=9)]) for e in f.OuterWire.OrderedEdges],wires=len(f.Wires))
f.exportBrep(str(W/'rib_reference_face.brep'))
(W/'rib_inventory.json').write_text(json.dumps(r,indent=2))
