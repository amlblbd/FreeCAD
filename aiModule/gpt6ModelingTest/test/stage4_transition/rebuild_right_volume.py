import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
exe=WORK/json.loads((WORK/'right_volume_build.json').read_text())['executable'];out=WORK/'right_join_volume.brep'
p=subprocess.run([str(exe),str(WORK/'right_corner_join_fixed.brep'),str(out)],capture_output=True,text=True,timeout=300)
r=dict(passed=False,rebuild=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('rebuild_right_volume',r)
if p.returncode==0:
    s=Part.Shape();s.read(str(out));r['geometry']=info(s,True)
    r['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and r['geometry']['bop']=='passed'
save('rebuild_right_volume',r)
