import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST))
import BPillarSurface

r={'left_variants':[]}
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
point=A.Vector(208,2,46)
ref_boundary=Part.makeCompound(doc.ReferenceSTEP.Shape.Faces)
dist,pairs,support=Part.Vertex(point).distToShape(ref_boundary)
r['right_reference_point']=dict(point=list(point),reference_boundary_distance=dist,
                                 nearest=[list(q) for q in pairs[0]],support=support,
                                 reference_inside=doc.ReferenceSTEP.Shape.isInside(point,1e-6,False))
save('finish_local',r)
for cut_y in [0.0,1.0]:
    s=Part.Shape();s.read(str(WORK/'split_left.brep'))
    s=s.cut(Part.makeBox(600,cut_y+40,4.9,A.Vector(-300,-40,40)))
    clip=Part.makeBox(600,80,4.9,A.Vector(-300,-40,40))
    for ix in [249,138,247]:
        p=Part.Shape();p.read(str(WORK/('part_'+str(ix)+'.brep')))
        s=s.fuse(p.common(clip))
    s=s.cut(hole_tool(138))
    row={'cut_y':cut_y,'geometry':info(s,True),
         'smallest_edges':[(e.Length,list(e.CenterOfMass)) for e in sorted(s.Edges,key=lambda e:e.Length)[:6]]}
    row['loops']=[dict(closed=Part.Wire(es).isClosed(),length=sum(e.Length for e in es)) for es in Part.sortEdges(s.section(Part.makePlane(600,140,A.Vector(-300,-70,44))).Edges)]
    r['left_variants'].append(row);save('finish_local',r)
    if row['geometry']['bop']=='passed' and row['geometry']['solids']==1 and len(row['loops'])==2:
        s.exportBrep(str(WORK/'left_finished.brep'));break
A.closeDocument(doc.Name)
