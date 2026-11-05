import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H));import MountFeature
def check(s):
    try:s.check(True);bop='passed'
    except Exception as e:bop=str(e)
    return dict(valid=s.isValid(),closed=s.isClosed(),solids=len(s.Solids),faces=len(s.Faces),bop=bop)
def save(r):(W/'assemble_typical.json').write_text(json.dumps(r,indent=2))
gate=json.loads((W/'build_typical.json').read_text());assert gate['passed']
assert hashlib.sha256((H/gate['file']).read_bytes()).hexdigest()==gate['sha256']
d=A.openDocument(str(H/'B_pillar_stage5_typical_mount.FCStd'))
d.TypicalMount.touch();d.recompute()
source=H.parent/'stage4_transition/B_pillar_stage4_engineering.FCStd'
sys.path.insert(0,str(H.parent));import BPillarSurface
base_doc=A.openDocument(str(source));shape=base_doc.TransitionRepairedBody.Shape.copy();A.closeDocument(base_doc.Name)
base=d.addObject('Part::Feature','Stage4EngineeringShell');base.Shape=shape
base.Label='Stage 4 engineering shell - known deviations retained'
f=d.addObject('Part::Fuse','ShellWithTypicalMount');f.Base=base;f.Tool=d.TypicalMount
f.Label='Stage 5 - shell plus one parametric mounting seat';d.recompute()
r=dict(passed=False,geometry=check(f.Shape),local_input_sha256=gate['sha256'],module_sha256=hashlib.sha256((H/'MountFeature.py').read_bytes()).hexdigest());save(r)
if not r['geometry']['valid'] or r['geometry']['solids']!=1 or r['geometry']['bop']!='passed':raise RuntimeError('Whole-body mount union failed')
for o in d.Objects:
    if o.ViewObject:o.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_first_mount.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithTypicalMount.Shape)
r['passed']=r['reload']['valid'] and r['reload']['closed'] and r['reload']['solids']==1 and r['reload']['bop']=='passed'
r['file']=target.name;r['sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
r['stage4_sha256']=hashlib.sha256(source.read_bytes()).hexdigest();save(r)
A.closeDocument(d.Name)
