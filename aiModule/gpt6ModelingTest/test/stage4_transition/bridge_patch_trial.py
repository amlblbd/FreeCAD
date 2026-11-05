import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for mode in ['cropped_vertical','normal','box_control']:
    row={'mode':mode};r.append(row)
    try:
        p=Part.Shape()
        if mode=='cropped_vertical':
            p.read(str(WORK/'projected_web_153.brep'))
            p=p.common(Part.makeBox(14,6,2.5,A.Vector(207,-1,44.902786)))
        elif mode=='normal':
            p.read(str(WORK/'projected_face_153.brep'))
            p=p.Faces[0].makeOffsetShape(-2.5,1e-4,fill=True)
            row['untrimmed']=info(p,True);save('bridge_patch_trial',r)
            p=p.common(Part.makeBox(14,6,2.5,A.Vector(207,-1,44.902786)))
        else:p=Part.makeBox(1,1,1.5,A.Vector(207.5,1.5,45.25))
        row['patch']=info(p,True);p.exportBrep(str(WORK/('bridge_'+mode+'.brep')));save('bridge_patch_trial',r)
        s=Part.Shape();s.read(str(WORK/'right_selective_47.5.brep'))
        s=s.fuse(p)
        row['result']=info(s,True);row['covers']=len(s.Solids)==1 and s.isInside(A.Vector(208,2,46),1e-6,False)
        s.exportBrep(str(WORK/('right_bridge_'+mode+'.brep')))
    except Exception as exc:row['error']=str(exc)
    save('bridge_patch_trial',r)
