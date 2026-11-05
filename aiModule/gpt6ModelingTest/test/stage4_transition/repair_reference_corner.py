"""Diagnose remaining reference corner blends separately from planar/normal web solids."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side in ['left','right']:
    row=dict(side=side);r.append(row);save('repair_reference_corner',r)
    src=WORK/(side+'_reference_web_continuity.brep');out=WORK/(side+'_reference_corner_fixed.brep')
    run=subprocess.run([kernel_executable(),str(src),str(out),'measuredtolerance','.02'],capture_output=True,text=True,timeout=180)
    row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr);save('repair_reference_corner',r)
    if run.returncode==0:
        s=Part.Shape();s.read(str(out));row['geometry']=info(s,True)
        row['passed']=s.isValid() and len(s.Solids)==1 and s.isClosed() and row['geometry']['bop']=='passed'
    save('repair_reference_corner',r)
