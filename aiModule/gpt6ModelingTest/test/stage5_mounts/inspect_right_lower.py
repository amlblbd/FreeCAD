import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
d=A.openDocument(str(H/'B_pillar_stage5_pad_local.FCStd'));m=d.SeatWithPad.Shape
r={}
for name,shape in [('reference',s),('model',m)]:
    r[name]=[]
    for z in [50.65,52,54,55,55.5]:
        sec=shape.section(Part.makePlane(12,12,A.Vector(136,-18,z)))
        r[name].append(dict(z=z,edges=[[[round(p.x,4),round(p.y,4)] for p in e.discretize(Deflection=.03)] for e in sec.Edges]))
(W/'right_lower_sections.json').write_text(json.dumps(r,indent=2))
A.closeDocument(d.Name)
