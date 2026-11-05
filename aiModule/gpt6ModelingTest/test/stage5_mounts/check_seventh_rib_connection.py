import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import TransverseRib,MountUnion,SeventhRib
d=A.openDocument(str(H/'B_pillar_stage5_seventh_rib_local.FCStd'));rib=d.SeventhTransverseRib.Shape;shell=d.LocalSupportShell.Shape
r=dict(passed=False,stations=[])
for x in [20,40,65,90,120,150,175,193]:
    line=Part.makeLine(A.Vector(x,-35,567.138786),A.Vector(x,30,567.138786))
    length=line.common(rib).common(shell).Length
    r['stations'].append(dict(x=x,overlap_length=length))
r['new_material']=rib.isInside(A.Vector(100,21,567.138786),1e-7,True) and not shell.isInside(A.Vector(100,21,567.138786),1e-7,True)
r['passed']=r['new_material'] and all(p['overlap_length']>.01 for p in r['stations'])
(W/'seventh_rib_connection.json').write_text(json.dumps(r,indent=2));A.closeDocument(d.Name)
assert r['passed']
