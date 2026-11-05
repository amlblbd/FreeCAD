import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
ref=doc.ReferenceSTEP.Shape
r={'left':[],'right_faces':[]}
for top in [44.866786,44.8,45.0,45.2]:
    s=Part.Shape();s.read(str(WORK/'split_left.brep'))
    s=s.cut(Part.makeBox(600,38,top-40,A.Vector(-300,-40,40)))
    clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
    try:
        for ix in [249,138,247]:
            p=Part.Shape();p.read(str(WORK/('part_'+str(ix)+'.brep')))
            s=s.fuse(p.common(clip))
        s=s.cut(hole_tool(138))
        row=dict(top=top,geometry=info(s,True))
        s.exportBrep(str(WORK/('left_top_'+str(top)+'.brep')))
    except Exception as e:row=dict(top=top,error=str(e))
    r['left'].append(row);save('interface_probe',r)
for i,f in enumerate(ref.Faces):
    if Part.Vertex(A.Vector(208,2,46)).distToShape(f)[0]<4:
        r['right_faces'].append(dict(index=i+1,surface=str(type(f.Surface)),bbox=bbox(f),area=f.Area,edges=[dict(length=e.Length,points=[list(v.Point) for v in e.Vertexes]) for e in f.Edges]))
save('interface_probe',r)
A.closeDocument(doc.Name)
