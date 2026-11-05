import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
assert json.loads((WORK/'smooth_right_corner_edge.json').read_text())['passed']
r=[]
for tol in [.001,.005,.02]:
    row=dict(tolerance=tol);r.append(row);save('join_right_corner_fuzzy',r)
    s=Part.Shape();s.read(str(WORK/'right_extended_holes.brep'))
    p=Part.Shape();p.read(str(WORK/'right_reference_corner_ready.brep'))
    box=Part.makeBox(35,14,15,A.Vector(195,-4,40));s=s.cut(box).fuse(p,tol)
    row['joined']=info(s,True);save('join_right_corner_fuzzy',r)
    if not s.isValid() or len(s.Solids)!=1:continue
    raw=WORK/'right_corner_join_raw.brep';out=WORK/'right_corner_join_fixed.brep';s.exportBrep(str(raw))
    run=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.02'],capture_output=True,text=True,timeout=180)
    row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
    if run.returncode:continue
    s=Part.Shape();s.read(str(out));row['final']=info(s,True)
    row['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and row['final']['bop']=='passed';save('join_right_corner_fuzzy',r)
    if row['passed']:break
