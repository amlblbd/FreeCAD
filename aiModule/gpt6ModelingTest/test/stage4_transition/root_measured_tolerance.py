"""Account for measured edge/pcurve mismatch, capped at 0.001 mm; full BOP remains required."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for side,x,z in [('left',-204,44),('right',206,46)]:
    row=dict(side=side);rows.append(row);save('root_measured_tolerance',rows)
    try:
        src=WORK/(side+'_contact_parameter_raw.brep');out=WORK/(side+'_root_measured.brep')
        run=subprocess.run([kernel_executable(),str(src),str(out),'measuredtolerance','.001'],capture_output=True,text=True,timeout=120)
        row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr);save('root_measured_tolerance',rows)
        if run.returncode:raise RuntimeError('Measured tolerance repair failed')
        s=Part.Shape();s.read(str(out));row['final']=info(s,True)
        row['root_inside']=s.isInside(A.Vector(x,-20,z),1e-6,False)
        row['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and row['final']['bop']=='passed' and row['root_inside']
    except Exception as exc:row['error']=str(exc)
    save('root_measured_tolerance',rows)
