import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for top in [44.8,44.866786,44.89]:
    row=dict(top=top);rows.append(row)
    try:
        s=Part.Shape();s.read(str(WORK/'left_candidate.brep'))
        p=Part.Shape();p.read(str(WORK/'sweep_left_main.brep'))
        p=p.common(Part.makeBox(30,40,top-40,A.Vector(-225,-35,40)))
        s=s.fuse(p);row['main']=info(s,True);save('root_lower_trial',rows)
        if len(s.Solids)!=1 or not s.isValid() or s.BoundBox.XMax < -150:continue
        q=Part.Shape();q.read(str(WORK/'root_fixed_left_ear.brep'))
        s=s.fuse(q).cut(hole_tool(138));row['final']=info(s,True)
        if s.isValid() and len(s.Solids)==1 and row['final']['bop']=='passed':
            s.exportBrep(str(WORK/'left_root_lower_candidate.brep'));row['passed']=True
            save('root_lower_trial',rows);break
    except Exception as exc:row['error']=str(exc)
    save('root_lower_trial',rows)
save('root_lower_trial',rows)
