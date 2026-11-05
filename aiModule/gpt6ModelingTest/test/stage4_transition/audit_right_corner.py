import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for name in ['right_reference_corner_fixed','right_normal_seam_fixed']:
    try:
        p=subprocess.run([kernel_executable(),str(WORK/(name+'.brep')),str(WORK/'unused.brep'),'audit','.02'],capture_output=True,text=True,timeout=240)
        r.append(dict(name=name,code=p.returncode,stdout=p.stdout,stderr=p.stderr))
    except Exception as exc:r.append(dict(name=name,error=str(exc)))
    save('audit_right_corner',r)
