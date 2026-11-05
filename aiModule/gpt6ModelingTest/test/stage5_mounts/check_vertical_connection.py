import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H));import VerticalRib,MountUnion
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
d=A.newDocument('VerticalConnected');o=VerticalRib.create(d,json.loads((H/'vertical_rib_profile.json').read_text()));d.recompute()
box=Part.makeBox(5,70,80,A.Vector(-175,-35,0));s=s.common(box)
r=dict(passed=False,stations=[])
for z in [15,25,35,45,55,65]:
 line=Part.makeLine(A.Vector(-172.68744,-35,z),A.Vector(-172.68744,35,z))
 r['stations'].append(dict(z=z,overlap=line.common(o.Shape).common(s).Length))
r['contact_volume']=s.common(o.Shape).Volume
r['rib_volume']=o.Shape.Volume
v=o.Shape.Volume;o.Thickness=1.2;d.recompute();o.Shape.check(True);assert abs(o.Shape.Volume/v-1.2)<1e-6;o.Thickness=1;d.recompute()
a=d.addObject('Part::Feature','LocalShell');a.Shape=s
f=d.addObject('PartDesign::FeaturePython','Connected');MountUnion.Union(f);f.Base=a;f.Tool=o;d.recompute();f.Shape.check(True)
assert f.Shape.isValid() and f.Shape.isClosed() and len(f.Shape.Solids)==1
r['passed']=all(x['overlap']>.01 for x in r['stations'])
p=H/'B_pillar_stage5_vertical_connected.FCStd';d.saveAs(str(p));A.closeDocument(d.Name)
d=A.openDocument(str(p));d.recompute();d.Connected.Shape.check(True);assert d.Connected.Shape.isValid() and len(d.Connected.Shape.Solids)==1;A.closeDocument(d.Name)
r['file']=p.name;r['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
(H/'vertical_connection_validation.json').write_text(json.dumps(r,indent=2));assert r['passed']
