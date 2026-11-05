import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,ids,top,hole in [('right',[153],47.5,134),('left',[194,202],44.9,138)]:
    for mode in ['vertical','normal']:
        row=dict(side=side,mode=mode,patches=[]);r.append(row);save('projected_join_trial',r)
        try:
            s=Part.Shape();s.read(str(WORK/(side+'_selective_'+str(top)+'.brep')))
            for ix in ids:
                p=Part.Shape()
                if mode=='vertical':p.read(str(WORK/('projected_web_'+str(ix)+'.brep')))
                else:
                    p.read(str(WORK/('projected_face_'+str(ix)+'.brep')))
                    p=p.Faces[0].makeOffsetShape(-2.5,1e-5,fill=True)
                pr=dict(face=ix,geometry=info(p,True));row['patches'].append(pr);save('projected_join_trial',r)
                assert pr['geometry']['bop']=='passed'
                p=p.common(Part.makeBox(600,80,top-40,A.Vector(-300,-40,40)))
                pr['trim']=info(p,True);save('projected_join_trial',r)
                p.exportBrep(str(WORK/('web_insert_'+str(ix)+'_'+mode+'.brep')))
                s=s.fuse(p)
                pr['join']=info(s,True);save('projected_join_trial',r)
            s=s.cut(hole_tool(hole));row['result']=info(s,True)
            if side=='right':row['covers']=s.isInside(A.Vector(208,2,46),1e-6,False)
            s.exportBrep(str(WORK/(side+'_projected_'+mode+'.brep')))
        except Exception as exc:row['error']=str(exc)
        save('projected_join_trial',r)
