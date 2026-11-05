import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
reference=Part.makeCompound(doc.ReferenceSTEP.Shape.Faces)
s=Part.Shape();s.read(str(WORK/'left_candidate.brep'));r=[]
baseline=Part.Shape();baseline.read(str(WORK/'split_left.brep'))
for x in [-208.,-212.,-216.]:
    p=Part.Vertex(A.Vector(x,4,44.84));row={'point':[x,4,44.84]}
    row['baseline_inside']=baseline.isInside(p.Vertexes[0].Point,1e-6,False)
    for label,target in [('reference_boundary',reference),('candidate',s),('baseline',baseline)]:
        d,ps,support=p.distToShape(target);row[label]=dict(distance=d,nearest=[list(v) for v in ps[0]],support=support)
    r.append(row);save('near_surface_witness',r)
A.closeDocument(doc.Name)
