"""Test shorter reference corner patches; preserve every accepted baseline."""
import sys, os, subprocess
sys.path.insert(0, os.environ['BPILLAR_TRANSITION'])
from common import *
base=Part.Shape(); base.read(str(WORK/'right_extended_holes.brep'))
corner=Part.Shape(); corner.read(str(WORK/'right_reference_corner_ready.brep'))
r=[]
for y in [8., 6., 9.]:
    row=dict(y=y, passed=False); r.append(row)
    try:
        box=Part.makeBox(35,y+4,15,A.Vector(195,-4,40))
        patch=corner.common(box)
        row['patch']=info(patch,True); save('relocate_right_corner_seam',r)
        if row['patch']['bop']!='passed' or not patch.isValid() or len(patch.Solids)!=1: continue
        joined=base.cut(box).fuse(patch,.001)
        raw=WORK/('right_seam_%s_raw.brep'%int(y)); out=WORK/('right_seam_%s_fixed.brep'%int(y))
        joined.exportBrep(str(raw))
        p=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.02'],capture_output=True,text=True,timeout=180)
        row['repair']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr)
        if p.returncode==0:
            fixed=Part.Shape(); fixed.read(str(out)); row['joined']=info(fixed,True)
            row['passed']=fixed.isValid() and fixed.isClosed() and len(fixed.Solids)==1 and row['joined']['bop']=='passed'
    except Exception as exc: row['error']=str(exc)
    save('relocate_right_corner_seam',r)
    if row['passed']: break
save('relocate_right_corner_seam',r)
