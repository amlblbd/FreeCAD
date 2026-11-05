import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H));import TransverseRib
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'));s=s.common(Part.makeBox(205,70,12,A.Vector(5,-35,585)))
d=A.openDocument(str(H/'B_pillar_stage5_top_details_local.FCStd'));r=dict(passed=False,features=[]);combined=s
for o in list(d.Objects):
 o.ConnectionAllowance=.35;d.recompute();o.Shape.check(True);contact=s.common(o.Shape).Volume
 r['features'].append(dict(name=o.Name,contact=contact));assert contact>.01
 combined=combined.fuse(o.Shape)
combined.check(True);assert combined.isValid() and combined.isClosed() and len(combined.Solids)==1
f=d.addObject('Part::Feature','ConnectedTopDetails');f.Shape=combined
for o in d.Objects:
 if o.ViewObject:o.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
p=H/'B_pillar_stage5_top_details_connected.FCStd';d.saveAs(str(p));A.closeDocument(d.Name)
d=A.openDocument(str(p));d.recompute();d.ConnectedTopDetails.Shape.check(True);assert d.ConnectedTopDetails.Shape.isValid() and len(d.ConnectedTopDetails.Shape.Solids)==1;A.closeDocument(d.Name)
r.update(passed=True,file=p.name);(H/'top_details_connection_validation.json').write_text(json.dumps(r,indent=2))
