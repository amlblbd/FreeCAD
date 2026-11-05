import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for name in ['left_main','left_ear','right_main','right_ear']:
    row={'name':name};r.append(row)
    src=WORK/('root_'+name+'.brep');out=WORK/('root_fixed_'+name+'.brep')
    run=subprocess.run([kernel_executable(),str(src),str(out),'sameparameter','.02'],capture_output=True,text=True,timeout=180)
    row.update(returncode=run.returncode,stdout=run.stdout,stderr=run.stderr)
    if not run.returncode:
        s=Part.Shape();s.read(str(out));row['geometry']=info(s,True);row['max_tolerance']=s.getTolerance(1)
    save('root_parameter_trial',r)
