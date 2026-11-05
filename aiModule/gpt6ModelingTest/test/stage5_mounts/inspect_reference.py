import os,json
from pathlib import Path
import FreeCAD as A,Part
HERE=Path(os.environ['BPILLAR_STAGE5']);WORK=HERE/'work'
s=Part.Shape();s.read(str(HERE.parent/'stage4_transition/work/reference_for_sampling.brep'))
r=[]
for i,f in enumerate(s.Faces,1):
    surf=f.Surface;b=f.BoundBox
    row=dict(diagnostic_index=i,type=type(surf).__name__,area=f.Area,center=list(f.CenterOfMass),bbox=[b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax])
    if isinstance(surf,Part.Cylinder):row.update(radius=surf.Radius,axis=list(surf.Axis),location=list(surf.Center))
    if isinstance(surf,Part.Plane):row.update(normal=list(f.normalAt(0,0)))
    r.append(row)
(WORK/'reference_inventory.json').write_text(json.dumps(r,indent=2))
print('Inventoried',len(r),'faces')
