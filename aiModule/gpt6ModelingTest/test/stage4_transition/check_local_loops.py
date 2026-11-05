import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,top,z in [('left',44.9,44.),('right',47.5,46.)]:
    s=Part.Shape();s.read(str(WORK/(side+'_selective_'+str(top)+'.brep')))
    edges=s.section(Part.makePlane(600,140,A.Vector(-300,-70,z))).Edges
    groups=Part.sortEdges(edges)
    row={'side':side,'loops':[dict(closed=Part.Wire(es).isClosed(),length=sum(e.Length for e in es)) for es in groups]}
    if side=='right':row['missing_point_distance']=Part.Vertex(A.Vector(208,2,46)).distToShape(s)[0]
    if side=='left':
        fixed=s.removeSplitter();row['refined']=info(fixed,True)
        fixed.exportBrep(str(WORK/'left_refined.brep'))
    r.append(row);save('check_local_loops',r)
