import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for reverse_body,reverse_patch in [(True,False),(False,True),(True,True)]:
    row=dict(reverse_body=reverse_body,reverse_patch=reverse_patch);rows.append(row)
    try:
        s=Part.Shape();s.read(str(WORK/'left_candidate.brep'))
        p=Part.Shape();p.read(str(WORK/'sweep_left_main.brep'))
        if reverse_body:s.reverse()
        if reverse_patch:p.reverse()
        row['body_far_inside']=s.isInside(A.Vector(1000,1000,1000),1e-6,False)
        row['patch_far_inside']=p.isInside(A.Vector(1000,1000,1000),1e-6,False)
        s=s.fuse(p);row['main']=info(s,True);save('root_orientation_trial',rows)
        if len(s.Solids)!=1 or not s.isValid() or s.BoundBox.XMax < -150:continue
        q=Part.Shape();q.read(str(WORK/'root_fixed_left_ear.brep'))
        s=s.fuse(q).cut(hole_tool(138));row['final']=info(s,True)
        if s.isValid() and len(s.Solids)==1 and row['final']['bop']=='passed':
            s.exportBrep(str(WORK/'left_root_candidate.brep'));row['passed']=True
            save('root_orientation_trial',rows);break
    except Exception as exc:row['error']=str(exc)
    save('root_orientation_trial',rows)
save('root_orientation_trial',rows)
