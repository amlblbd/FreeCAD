import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,z in [('left',44.84),('right',47.35)]:
    s=Part.Shape();s.read(str(WORK/(side+'_candidate.brep')))
    sec=s.section(Part.makePlane(600,140,A.Vector(-300,-70,z)))
    row=dict(side=side,z=z,edges=[],groups=[])
    for i,e in enumerate(sec.Edges):row['edges'].append(dict(index=i,length=e.Length,vertices=[dict(point=list(v.Point),tol=v.getTolerance(1)) for v in e.Vertexes]))
    for es in Part.sortEdges(sec.Edges):
        w=Part.Wire(es);row['groups'].append(dict(input_edges=len(es),wire_edges=len(w.Edges),sum_length=sum(e.Length for e in es),wire_length=w.Length,closed=w.isClosed()))
    r.append(row);save('section_graph_probe',r)
