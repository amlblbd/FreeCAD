import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,x in [('left',-230),('right',195)]:
    row=dict(side=side);r.append(row);save('close_reference_corners',r)
    try:
        refpath=WORK/(side+'_reference_corner_fixed.brep')
        p=Part.Shape();p.read(str(refpath))
        if side=='right':
            healed=WORK/'right_reference_corner_small.brep'
            run=subprocess.run([kernel_executable(),str(refpath),str(healed),'small','.005'],capture_output=True,text=True,timeout=180)
            row['heal']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
            if run.returncode:raise RuntimeError('Corner short-edge repair failed')
            p=Part.Shape();p.read(str(healed))
        row['corner']=info(p,True);save('close_reference_corners',r)
        if row['corner']['bop']!='passed':raise RuntimeError('Corner BOP failed')
        s=Part.Shape();s.read(str(WORK/(side+'_extended_holes.brep')))
        cutter=Part.makeBox(35,14,15,A.Vector(x,-4,40));s=s.cut(cutter).fuse(p)
        row['joined']=info(s,True);save('close_reference_corners',r)
        if not s.isValid() or len(s.Solids)!=1:raise RuntimeError('Corner join failed')
        raw=WORK/(side+'_corner_join_raw.brep');out=WORK/(side+'_corner_join_fixed.brep');s.exportBrep(str(raw))
        run=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.02'],capture_output=True,text=True,timeout=180)
        row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
        if run.returncode:raise RuntimeError('Corner parameter repair failed')
        s=Part.Shape();s.read(str(out));row['final']=info(s,True)
        row['passed']=s.isValid() and len(s.Solids)==1 and s.isClosed() and row['final']['bop']=='passed'
    except Exception as exc:row['error']=str(exc)
    save('close_reference_corners',r)
