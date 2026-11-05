import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import TransverseRib,MountUnion,EighthRib
d=A.openDocument(str(H/'B_pillar_stage5_eighth_rib_local.FCStd'));rib=d.EighthTransverseRib.Shape;shell=d.LocalSupportShell.Shape
r=dict(passed=False,stations=[])
for x in [-35,-15,10,40,70,100,130,155]:
    line=Part.makeLine(A.Vector(x,-35,276.378517),A.Vector(x,30,276.378517))
    length=line.common(rib).common(shell).Length
    r['stations'].append(dict(x=x,overlap_length=length))
r['new_material']=rib.isInside(A.Vector(70,16,276.378517),1e-7,True) and not shell.isInside(A.Vector(70,16,276.378517),1e-7,True)
r['passed']=r['new_material'] and all(p['overlap_length']>.01 for p in r['stations'])
(W/'eighth_rib_connection.json').write_text(json.dumps(r,indent=2));A.closeDocument(d.Name)
assert r['passed']
