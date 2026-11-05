import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H));import ObliqueRib
r=json.loads((H/'oblique_transition_survey.json').read_text());d=A.newDocument('ObliqueLocal');o=d.addObject('PartDesign::FeaturePython','ObliqueRib');ObliqueRib.Rib(o)
o.Outline=[A.Vector(x,y,0) for x,y in r['outline']]
u=A.Vector(*r['axis_u']);v=A.Vector(*r['axis_v']);n=A.Vector(*r['normal']);m=A.Matrix();m.A11,m.A21,m.A31=u;m.A12,m.A22,m.A32=v;m.A13,m.A23,m.A33=n
o.Placement=A.Placement(A.Vector(*r['origin']),A.Rotation(m));d.recompute()
def check():
 o.Shape.check(True);assert o.Shape.isValid() and o.Shape.isClosed() and len(o.Shape.Solids)==1
check();vol=o.Shape.Volume;o.Thickness=1.2;d.recompute();check();assert abs(o.Shape.Volume/vol-1.2)<1e-6;o.Thickness=1;d.recompute()
p=H/'B_pillar_stage5_oblique_local.FCStd';d.saveAs(str(p));A.closeDocument(d.Name);d=A.openDocument(str(p));o=d.ObliqueRib;d.recompute();check();A.closeDocument(d.Name)
(H/'oblique_local_validation.json').write_text(json.dumps(dict(passed=True,scope='Local oblique rib only; transition and assembly pending',volume=vol,thickness_trial=1.2,file=p.name),indent=2))
