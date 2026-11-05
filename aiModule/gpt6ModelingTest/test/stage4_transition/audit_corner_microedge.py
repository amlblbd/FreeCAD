import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
p=subprocess.run([kernel_executable(),str(WORK/'right_corner_microedge.brep'),str(WORK/'unused.brep'),'auditcurves','.02'],capture_output=True,text=True,timeout=120)
save('audit_corner_microedge',dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr))
