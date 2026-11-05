import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'right_reference_corner_fixed.brep'));bad={8,10,12,14,16,24,25,26,27,28,29};r=[]
for ix,f in enumerate(s.Faces,1):
    edges=[j for j,e in enumerate(s.Edges,1) if any(e.isSame(q) for q in f.Edges)]
    if bad.intersection(edges):r.append(dict(face=ix,surface=type(f.Surface).__name__,area=f.Area,edges=edges,bbox=bbox(f)))
save('inspect_right_corner_faces',r)
