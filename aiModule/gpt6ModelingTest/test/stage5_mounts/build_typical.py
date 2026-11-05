import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
from MountFeature import create
def check(s):
    try:s.check(True);bop='passed'
    except Exception as e:bop=str(e)
    return dict(valid=s.isValid(),closed=s.isClosed(),solids=len(s.Solids),faces=len(s.Faces),volume=s.Volume,bop=bop)
def save(r):(W/'build_typical.json').write_text(json.dumps(r,indent=2))
d=A.newDocument('Stage5TypicalMount');o=create(d);d.recompute()
assert abs(o.DatumY.Value+12.716769)<1e-8
r=dict(passed=False,geometry=check(o.Shape));save(r)
assert r['geometry']['valid'] and r['geometry']['solids']==1 and r['geometry']['bop']=='passed'
original=o.Shape.copy();original_volume=o.Shape.Volume
o.Wall=2.8;d.recompute();r['wall_perturbation']=check(o.Shape);r['wall_volume_change']=o.Shape.Volume-original_volume
save(r);assert o.Shape.isValid() and abs(r['wall_volume_change'])>1
o.Wall=2.5;o.DatumX=144.31256;d.recompute();r['datum_shift']=o.Shape.Solids[0].CenterOfMass.x-original.Solids[0].CenterOfMass.x
save(r);assert abs(r['datum_shift']-10)<1e-6, str(r['datum_shift'])
o.DatumX=134.31256;d.recompute()
o.Shape.exportBrep(str(W/'typical_mount.brep'))
ref=Part.Shape();ref.read(str(W/'typical_reference.brep'))
g=d.addObject('App::DocumentObjectGroup','ReferenceComparison')
f=d.addObject('Part::Feature','ReferenceMount');f.Shape=ref;g.addObject(f)
if f.ViewObject:f.ViewObject.Visibility=False
target=H/'B_pillar_stage5_typical_mount.FCStd';d.recompute();d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();o=d.TypicalMount;r['reload']=check(o.Shape)
r['passed']=r['reload']['valid'] and r['reload']['closed'] and r['reload']['solids']==1 and r['reload']['bop']=='passed'
r['file']=target.name;r['sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
Part.export([o],str(H/'B_pillar_stage5_typical_mount.step'))
lines=[[list(p) for p in e.discretize(Deflection=.05)] for e in o.Shape.Edges]
(W/'typical_model_lines.json').write_text(json.dumps(lines))
save(r);A.closeDocument(d.Name)
