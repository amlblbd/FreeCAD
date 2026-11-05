import os,json,math
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';f=Part.Shape();f.read(str(W/'rib_reference_face.brep'))
edges=f.Faces[0].OuterWire.OrderedEdges;pts=[]
for i,e in enumerate(edges):
    q=e.discretize(Number=max(2,math.ceil(e.Length/3)+1))
    if pts:
        if (q[-1]-pts[-1]).Length<(q[0]-pts[-1]).Length:q.reverse()
    else:
        nxt=edges[1].Vertexes
        if min((q[0]-v.Point).Length for v in nxt)<min((q[-1]-v.Point).Length for v in nxt):q.reverse()
    pts.extend(q if not pts else q[1:])
if (pts[-1]-pts[0]).Length<.01:pts.pop()
points=[[round(p.x-70,5),round(p.y,5),0] for p in pts]
(H/'rib_profile.json').write_text(json.dumps(dict(datum=[70,0,336.638786],points=points,source='Spatially selected reference horizontal face; sampled at <=3 mm edge intervals.'),indent=2))
