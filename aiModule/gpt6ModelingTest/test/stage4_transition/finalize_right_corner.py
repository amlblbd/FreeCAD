import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
out=WORK/'right_reference_corner_ready.brep'
p=subprocess.run([kernel_executable(),str(WORK/'right_corner_microedge.brep'),str(out),'continuity','.005'],capture_output=True,text=True,timeout=180)
r=dict(passed=False,repair=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('finalize_right_corner',r)
if p.returncode==0:
    s=Part.Shape();s.read(str(out));r['geometry']=info(s,True)
    r['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and r['geometry']['bop']=='passed'
save('finalize_right_corner',r)
