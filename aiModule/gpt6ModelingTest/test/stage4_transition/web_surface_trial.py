import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
r={'left':[],'right':[]}
for cliptop in [44.9,45.0]:
    try:
        s=Part.Shape();s.read(str(WORK/'split_left.brep'))
        s=s.cut(Part.makeBox(600,38,4.8,A.Vector(-300,-40,40)))
        clip=Part.makeBox(600,80,cliptop-40,A.Vector(-300,-40,40))
        for ix in [249,138,247]:
            p=Part.Shape();p.read(str(WORK/('part_'+str(ix)+'.brep')));s=s.fuse(p.common(clip))
        s=s.cut(hole_tool(138))
        row=dict(cliptop=cliptop,geometry=info(s,True));s.exportBrep(str(WORK/('left_overlap_'+str(cliptop)+'.brep')))
    except Exception as exc:row=dict(cliptop=cliptop,error=str(exc))
    r['left'].append(row);save('web_surface_trial',r)
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
for mode in ['vertical','normal']:
    try:
        f=doc.ReferenceSTEP.Shape.Faces[152]
        p=f.extrude(A.Vector(0,0,-2.5)) if mode=='vertical' else f.makeOffsetShape(-2.5,1e-5,fill=True)
        row=dict(mode=mode,patch=info(p,True));r['right'].append(row);save('web_surface_trial',r)
        p=p.common(Part.makeBox(600,80,7.5,A.Vector(-300,-40,40)))
        row['trim']=info(p,True);p.exportBrep(str(WORK/('web_'+mode+'.brep')));save('web_surface_trial',r)
        s=Part.Shape();s.read(str(WORK/'right_selective_47.5.brep'))
        s=s.fuse(p).cut(hole_tool(134))
        row['result']=info(s,True);row['covers']=s.isInside(A.Vector(208,2,46),1e-6,False)
        s.exportBrep(str(WORK/('right_web_'+mode+'.brep')))
    except Exception as exc:r['right'].append(dict(mode=mode,error=str(exc)))
    save('web_surface_trial',r)
A.closeDocument(doc.Name)
