import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H));import AsymmetricMount
d=A.newDocument('Probe');o=d.addObject('PartDesign::FeaturePython','Seat');AsymmetricMount.Mount(o);o.Depth=48;o.RootOverlap=1;o.RootSlopeX=0;o.RootSlopeZ=0;d.recompute()
def info(s):return dict(volume=s.Volume,orientation=s.Orientation,bbox=[s.BoundBox.XMin,s.BoundBox.YMin,s.BoundBox.ZMin,s.BoundBox.XMax,s.BoundBox.YMax,s.BoundBox.ZMax],left_inside=s.isInside(A.Vector(120.31256,-12.466769,60.638786),1e-7,True))
r=dict(raw=info(o.Shape));o.Shape.exportBrep(str(W/'asymmetric_uncut.brep'))
b=Part.Shape();b.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
box=Part.makeBox(49,90,39,A.Vector(105,-40,49));void=box.cut(b)
r['voids']=[dict(volume=s.Volume,back=s.isInside(A.Vector(134.31256,49,60),1e-7,True),front=s.isInside(A.Vector(134.31256,-30,60),1e-7,True)) for s in void.Solids]
(W/'diagnose_asymmetric.json').write_text(json.dumps(r,indent=2))
