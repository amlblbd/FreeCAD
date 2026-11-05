import os,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work'
body=Part.Shape();body.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
mount=Part.Shape();mount.read(str(W/'typical_mount.brep'))
r=dict(rays=[])
for x,z in [(121,412),(121,428),(134.31256,431),(147,412),(147,428),(134.31256,420)]:
    line=Part.makeLine(A.Vector(x,-25,z),A.Vector(x,40,z));q=body.section(line)
    r['rays'].append(dict(x=x,z=z,y=sorted(v.Point.y for v in q.Vertexes)))
common=body.common(mount);r['intersection_volume']=sum(abs(s.Volume) for s in common.Solids)
r['hole_center_clear']=not mount.isInside(A.Vector(134.31256,-11.466769,419.538786),1e-7,True)
r['slot_mouth_clear']=not mount.isInside(A.Vector(134.31256,-11.466769,411.838786),1e-7,True)
r['left_front_material']=mount.isInside(A.Vector(128,-11.466769,419),1e-7,True)
r['right_front_material']=mount.isInside(A.Vector(140.5,-11.466769,419),1e-7,True)
(W/'check_interface.json').write_text(json.dumps(r,indent=2))
