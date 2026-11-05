import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for seam in [8.,9.,7.,6.]:
    row=dict(seam=seam);r.append(row);save('connect_right_normal_web',r)
    try:
        assembly=Part.Shape();assembly.read(str(WORK/'right_normal_web_assembly.brep'))
        cutter=Part.makeBox(600,40+seam,7.85,A.Vector(-300,-40,40));assembly=assembly.common(cutter)
        s=Part.Shape();s.read(str(WORK/'split_right.brep'));s=s.cut(cutter).fuse(assembly)
        row['raw']=info(s,True);save('connect_right_normal_web',r)
        if not s.isValid() or len(s.Solids)!=1:continue
        raw=WORK/'right_normal_seam_raw.brep';out=WORK/'right_normal_seam_fixed.brep';s.exportBrep(str(raw))
        run=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.005'],capture_output=True,text=True,timeout=120)
        row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
        if run.returncode:continue
        s=Part.Shape();s.read(str(out));row['final']=info(s,True)
        row['passed']=s.isValid() and len(s.Solids)==1 and s.isClosed() and row['final']['bop']=='passed'
        if row['passed']:
            s.exportBrep(str(WORK/'right_normal_web_connected.brep'))
            assembly.exportBrep(str(WORK/'right_normal_web_final_assembly.brep'));save('connect_right_normal_web',r);break
    except Exception as exc:row['error']=str(exc)
    save('connect_right_normal_web',r)
