import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for ymax in [-2.01,-3.,-5.]:
    row=dict(ymax=ymax);rows.append(row)
    try:
        s=Part.Shape();s.read(str(WORK/'left_candidate.brep'))
        p=Part.Shape();p.read(str(WORK/'sweep_left_main.brep'))
        p=p.common(Part.makeBox(30,40+ymax,20,A.Vector(-225,-40,35)))
        row['patch']=info(p,True)
        s=s.fuse(p);row['main']=info(s,True);save('root_trim_trial',rows)
        if len(s.Solids)!=1 or not s.isValid():continue
        q=Part.Shape();q.read(str(WORK/'root_fixed_left_ear.brep'))
        s=s.fuse(q).cut(hole_tool(138));row['final']=info(s,True)
        if len(s.Solids)==1 and row['final']['bop']=='passed':
            s.exportBrep(str(WORK/'left_root_candidate.brep'))
            p.exportBrep(str(WORK/'left_root_main_trimmed.brep'))
            row['passed']=True;save('root_trim_trial',rows);break
    except Exception as exc:row['error']=str(exc)
    save('root_trim_trial',rows)
save('root_trim_trial',rows)
