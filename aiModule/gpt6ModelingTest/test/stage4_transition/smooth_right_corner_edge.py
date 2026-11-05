import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
exe=WORK/json.loads((WORK/'right_smoother_build.json').read_text())['executable'];out=WORK/'right_corner_smooth.brep'
p=subprocess.run([str(exe),str(WORK/'right_corner_microedge.brep'),str(out),'.001'],capture_output=True,text=True,timeout=120)
r=dict(passed=False,repair=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('smooth_right_corner_edge',r)
if p.returncode==0:
    s=Part.Shape();s.read(str(out));r['geometry']=info(s,True)
    if r['geometry']['bop']!='passed':
        fixed=WORK/'right_corner_smooth_parameters.brep'
        p=subprocess.run([kernel_executable(),str(out),str(fixed),'measuredtolerance','.02'],capture_output=True,text=True,timeout=120)
        r['parameter_repair']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr)
        if p.returncode==0:s=Part.Shape();s.read(str(fixed));r['geometry']=info(s,True)
    r['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and r['geometry']['bop']=='passed'
    if r['passed']:s.exportBrep(str(WORK/'right_reference_corner_ready.brep'))
save('smooth_right_corner_edge',r)
