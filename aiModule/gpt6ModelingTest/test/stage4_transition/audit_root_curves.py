import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for name in ['left_contact_parameter_raw','left_contact_parameter_fixed','right_contact_parameter_raw','right_contact_parameter_fixed']:
    path=WORK/(name+'.brep')
    if not path.exists():continue
    p=subprocess.run([kernel_executable(),str(path),str(WORK/'unused.brep'),'auditcurves','.02'],capture_output=True,text=True,timeout=180)
    r.append(dict(name=name,code=p.returncode,output=p.stdout,stderr=p.stderr));save('audit_root_curves',r)
