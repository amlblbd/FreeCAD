import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=dict(passed=False);out=WORK/'right_join_small.brep'
p=subprocess.run([kernel_executable(),str(WORK/'right_corner_join_fixed.brep'),str(out),'small','.005'],capture_output=True,text=True,timeout=180)
r['small']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('finalize_right_join',r)
if p.returncode==0:
    s=Part.Shape();s.read(str(out));r['geometry']=info(s,True);save('finalize_right_join',r)
    if 'GeomAbs_C0' in r['geometry']['bop']:
        exe=WORK/json.loads((WORK/'right_smoother_build.json').read_text())['executable'];smooth=WORK/'right_join_smooth.brep'
        p=subprocess.run([str(exe),str(out),str(smooth),'.001'],capture_output=True,text=True,timeout=120)
        r['smooth']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr)
        if p.returncode==0:s=Part.Shape();s.read(str(smooth));r['geometry']=info(s,True)
    r['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and r['geometry']['bop']=='passed'
    if r['passed']:s.exportBrep(str(WORK/'right_corner_join_verified.brep'))
save('finalize_right_join',r)
