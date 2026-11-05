"""Move the shared seam off the right transition's intersecting faces."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for seam in [-1.5,-2.5,-1.,.5]:
    row=dict(seam=seam);r.append(row);save('root_right_seam_search',r)
    try:
        a=Part.Shape();a.read(str(WORK/'right_root_assembly_checked.brep'))
        cutter=Part.makeBox(600,40+seam,7.85,A.Vector(-300,-40,40));a=a.common(cutter)
        s=Part.Shape();s.read(str(WORK/'split_right.brep'));s=s.cut(cutter).fuse(a)
        row['raw']=info(s,True);save('root_right_seam_search',r)
        if not s.isValid() or len(s.Solids)!=1:continue
        src=WORK/('right_seam_'+str(seam)+'_raw.brep');out=WORK/('right_seam_'+str(seam)+'.brep');s.exportBrep(str(src))
        run=subprocess.run([kernel_executable(),str(src),str(out),'measuredtolerance','.001'],capture_output=True,text=True,timeout=120)
        row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
        if run.returncode:continue
        s=Part.Shape();s.read(str(out));row['final']=info(s,True)
        row['root_inside']=s.isInside(A.Vector(206,-20,46),1e-6,False)
        row['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and row['final']['bop']=='passed' and row['root_inside']
        if row['passed']:s.exportBrep(str(WORK/'right_root_connected.brep'));save('root_right_seam_search',r);break
    except Exception as exc:row['error']=str(exc)
    save('root_right_seam_search',r)
