"""Integrate checked local solids under the user-approved practical acceptance."""
import sys,os,subprocess,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=dict(passed=False,policy='Valid closed single solid, BOP and holes required; measured local reference deviations accepted and disclosed.',steps=[])
body=Part.Shape();body.read(str(WORK/'split_full_source.brep'))
for side,name in [('left','left_corner_join_fixed'),('right','right_seam_8_fixed')]:
    x,top,seam=(-300,45.3,4.) if side=='left' else (180,47.85,3.)
    cutter=Part.makeBox(120,40+seam,top-40,A.Vector(x,-40,40))
    replacement=Part.Shape();replacement.read(str(WORK/(name+'.brep')))
    row=dict(side=side,input_sha256=hashlib.sha256((WORK/(name+'.brep')).read_bytes()).hexdigest())
    r['steps'].append(row);save('integrate_practical_boxes',r)
    body=body.cut(cutter).fuse(replacement.common(cutter),.001)
    cx,cy=(-230,10.) if side=='left' else (195,8.)
    corner=Part.makeBox(35,cy+4,15,A.Vector(cx,-4,40))
    body=body.cut(corner).fuse(replacement.common(corner),.001)
    row['geometry']=info(body);save('integrate_practical_boxes',r)
    if not body.isValid() or len(body.Solids)!=1:raise RuntimeError('Integration failed: '+side)
raw=WORK/'practical_raw.brep';out=WORK/'practical_candidate.brep';body.exportBrep(str(raw))
p=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.02'],capture_output=True,text=True,timeout=300)
r['repair']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('integrate_practical_boxes',r)
if p.returncode:raise RuntimeError('Integration parameter repair failed')
body=Part.Shape();body.read(str(out));r['geometry']=info(body,True)
r['holes']={str(ix):sum(abs(s.Volume) for s in body.common(hole_tool(ix)).Solids) for ix in [138,134]}
r['passed']=body.isValid() and body.isClosed() and len(body.Solids)==1 and r['geometry']['bop']=='passed' and all(v<1e-6 for v in r['holes'].values())
r['candidate_sha256']=hashlib.sha256(out.read_bytes()).hexdigest();save('integrate_practical_boxes',r)
