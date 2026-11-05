"""Repair edge/surface parameter agreement at the common planar interface."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for side,top,x,z in [('left',45.3,-204,44),('right',47.85,206,46)]:
    row=dict(side=side);rows.append(row);save('root_contact_parameter',rows)
    try:
        a=Part.Shape();a.read(str(WORK/(side+'_root_assembly_checked.brep')))
        cutter=Part.makeBox(600,38,top-40,A.Vector(-300,-40,40))
        a=a.common(cutter)
        s=Part.Shape();s.read(str(WORK/('split_'+side+'.brep')))
        s=s.cut(cutter).fuse(a)
        row['raw']=info(s,True)
        src=WORK/(side+'_contact_parameter_raw.brep');out=WORK/(side+'_contact_parameter_fixed.brep');s.exportBrep(str(src))
        run=subprocess.run([kernel_executable(),str(src),str(out),'sameparameter','.02'],capture_output=True,text=True,timeout=180)
        row['heal']=dict(code=run.returncode,stdout=run.stdout)
        if run.returncode:raise RuntimeError('Parameter repair failed')
        s=Part.Shape();s.read(str(out));row['final']=info(s,True)
        row['root_inside']=s.isInside(A.Vector(x,-20,z),1e-6,False)
        row['passed']=s.isValid() and len(s.Solids)==1 and row['final']['bop']=='passed' and row['root_inside']
    except Exception as exc:row['error']=str(exc)
    save('root_contact_parameter',rows)
