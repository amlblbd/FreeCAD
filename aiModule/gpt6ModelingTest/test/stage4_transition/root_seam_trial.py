import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for delta in [.0001,-.0001,.005,-.005]:
    row=dict(z_shift=delta);rows.append(row)
    try:
        s=Part.Shape();s.read(str(WORK/'left_candidate.brep'))
        p=Part.Shape();p.read(str(WORK/'sweep_left_main.brep'));p.translate(A.Vector(0,0,delta))
        s=s.fuse(p);row['main']=info(s,True);save('root_seam_trial',rows)
        if len(s.Solids)!=1:continue
        src=WORK/'left_seam_raw.brep';s.exportBrep(str(src))
        if not s.isValid() or row['main']['bop']!='passed':
            out=WORK/'left_seam_healed.brep'
            run=subprocess.run([kernel_executable(),str(src),str(out),'both','.02'],capture_output=True,text=True,timeout=120)
            row['heal']=dict(code=run.returncode,stdout=run.stdout)
            if run.returncode:continue
            s=Part.Shape();s.read(str(out))
        q=Part.Shape();q.read(str(WORK/'root_fixed_left_ear.brep'))
        s=s.fuse(q).cut(hole_tool(138));row['final']=info(s,True)
        if s.isValid() and len(s.Solids)==1 and row['final']['bop']=='passed':
            s.exportBrep(str(WORK/'left_root_candidate.brep'));row['passed']=True
            save('root_seam_trial',rows);break
    except Exception as exc:row['error']=str(exc)
    save('root_seam_trial',rows)
save('root_seam_trial',rows)
