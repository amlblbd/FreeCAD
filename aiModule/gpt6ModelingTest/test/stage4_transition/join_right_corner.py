import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
assert json.loads((WORK/'smooth_right_corner_edge.json').read_text())['passed']
s=Part.Shape();s.read(str(WORK/'right_extended_holes.brep'))
p=Part.Shape();p.read(str(WORK/'right_reference_corner_ready.brep'));p.check(True)
box=Part.makeBox(35,14,15,A.Vector(195,-4,40));s=s.cut(box).fuse(p)
r=dict(passed=False,joined=info(s,True));save('join_right_corner',r)
if not s.isValid() or len(s.Solids)!=1:raise RuntimeError('Right corner union failed')
raw=WORK/'right_corner_join_raw.brep';out=WORK/'right_corner_join_fixed.brep';s.exportBrep(str(raw))
p=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.02'],capture_output=True,text=True,timeout=180)
r['repair']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('join_right_corner',r)
if p.returncode:raise RuntimeError('Right join parameter repair failed')
s=Part.Shape();s.read(str(out));r['final']=info(s,True)
r['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and r['final']['bop']=='passed';save('join_right_corner',r)
