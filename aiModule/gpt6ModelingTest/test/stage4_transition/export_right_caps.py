import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'right_normal_seam_fixed.brep'));r=[]
for ix in [125,131]:
    f=s.Faces[ix-1];loops=[]
    for w in f.Wires:
        ps=[]
        for e in w.OrderedEdges:
            points=e.discretize(Number=101)
            if e.Orientation=='Reversed':points.reverse()
            ps.extend([list(p) for p in points[:-1]])
        area=abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ps,ps[1:]+ps[:1])))/2
        loops.append(dict(points=ps,area=area,outer=w.isSame(f.OuterWire)))
    r.append(dict(face=ix,area=f.Area,loops=loops))
save('export_right_caps',r)
