import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for source in ['root_fixed_left_main','sweep_left_main']:
    for tolerance in [.005,.02]:
        row=dict(source=source,tolerance=tolerance);rows.append(row)
        try:
            s=Part.Shape();s.read(str(WORK/'left_candidate.brep'))
            p=Part.Shape();p.read(str(WORK/(source+'.brep')))
            s=s.fuse(p,tolerance);row['main']=info(s,True);save('root_fuzzy_trial',rows)
            if len(s.Solids)!=1 or not s.isValid():continue
            p=Part.Shape();p.read(str(WORK/'root_fixed_left_ear.brep'))
            s=s.fuse(p,tolerance).cut(hole_tool(138));row['final']=info(s,True)
            if len(s.Solids)==1 and row['final']['bop']=='passed':
                s.exportBrep(str(WORK/'left_root_candidate.brep'))
                row['passed']=True;save('root_fuzzy_trial',rows);break
        except Exception as exc:row['error']=str(exc)
        save('root_fuzzy_trial',rows)
    if rows[-1].get('passed'):break
save('root_fuzzy_trial',rows)
