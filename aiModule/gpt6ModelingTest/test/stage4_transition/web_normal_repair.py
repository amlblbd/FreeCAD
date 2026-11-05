import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for ix in [194,202,153]:
    src=WORK/('web_normal_'+str(ix)+'.brep')
    if not src.exists():continue
    row=dict(face=ix);r.append(row)
    out=WORK/('web_normal_fixed_'+str(ix)+'.brep')
    run=subprocess.run([kernel_executable(),str(src),str(out),'measuredtolerance','.005'],capture_output=True,text=True,timeout=120)
    row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
    if run.returncode==0:
        s=Part.Shape();s.read(str(out));row['geometry']=info(s,True)
    save('web_normal_repair',r)
