import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for mode in ['normal','vertical']:
    row=dict(mode=mode,patches=[]);r.append(row)
    s=Part.Shape();s.read(str(WORK/'left_selective_44.9.brep'))
    try:
        for ix in [194,202]:
            p=Part.Shape();p.read(str(WORK/('projected_face_'+str(ix)+'.brep')))
            p=p.Faces[0].makeOffsetShape(-2.5,1e-4,fill=True) if mode=='normal' else p.Faces[0].extrude(A.Vector(0,0,-2.5))
            pr=dict(face=ix,geometry=info(p,True));row['patches'].append(pr);save('left_smooth_web_trial',r)
            if pr['geometry']['bop']!='passed':break
            p=p.common(Part.makeBox(18,5,2.5,A.Vector(-222,1,42.366786)))
            pr['cropped']=info(p,True);p.exportBrep(str(WORK/('left_smooth_patch_'+str(ix)+'_'+mode+'.brep')))
            s=s.fuse(p);pr['join']=info(s,True);save('left_smooth_web_trial',r)
        row['result']=info(s,True);s.exportBrep(str(WORK/('left_smooth_'+mode+'.brep')))
    except Exception as exc:row['error']=str(exc)
    save('left_smooth_web_trial',r)
