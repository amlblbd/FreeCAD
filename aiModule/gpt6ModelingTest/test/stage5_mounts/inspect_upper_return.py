import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,UpperPost,UpperPad
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
d=A.openDocument(str(H/'B_pillar_stage5_upper_pad_local.FCStd'));m=d.UpperSeatWithPad.Shape
r={}
for name,shape in [('reference',s),('model',m)]:
    r[name]=[]
    for z in [524.95,526.3,528.3,529.3,529.8]:
        sec=shape.section(Part.makePlane(12,12,A.Vector(63,-13,z)))
        r[name].append(dict(z=z,edges=[[[round(p.x,4),round(p.y,4)] for p in e.discretize(Deflection=.03)] for e in sec.Edges]))
(W/'upper_return_sections.json').write_text(json.dumps(r,indent=2))
A.closeDocument(d.Name)
