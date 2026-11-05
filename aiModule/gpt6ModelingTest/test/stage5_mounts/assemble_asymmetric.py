import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def check(s):
    try:s.check(True);bop='passed'
    except Exception as e:bop=str(e)
    return dict(valid=s.isValid(),closed=s.isClosed(),solids=len(s.Solids),faces=len(s.Faces),bop=bop)
def good(q):return q['valid'] and q['closed'] and q['solids']==1 and q['bop']=='passed'
r=dict(passed=False)
def save():(W/'assemble_asymmetric.json').write_text(json.dumps(r,indent=2))
baseline=json.loads((H/'validation_lower.json').read_text());local=json.loads((W/'build_asymmetric_local.json').read_text())
assert baseline['passed'] and local['passed']
source=H/baseline['file'];assert sha(source)==baseline['sha256']
assert sha(H/local['file'])==local['sha256']
r.update(input_sha256=sha(source),local_sha256=local['sha256'],module_sha256=sha(H/'AsymmetricMount.py'));save()
d=A.openDocument(str(source));o=d.addObject('PartDesign::FeaturePython','AsymmetricMount');AsymmetricMount.Mount(o)
for name,value in local['parameters'].items():setattr(o,name,value)
o.SupportShell=d.Stage4EngineeringShell;o.Label='Right lower asymmetric mounting seat - forward clip pending';d.recompute()
r['local']=check(o.Shape);save();assert good(r['local'])
ref=Part.Shape();ref.read(str(W/'asymmetric_reference.brep'));f=d.addObject('Part::Feature','AsymmetricReference');f.Shape=ref
f=d.addObject('PartDesign::FeaturePython','ShellWithFourMounts');MountUnion.Union(f);f.Base=d.ShellWithThreeMounts;f.Tool=o
f.Label='Stage 5 - four mounting seats, forward clip pending';d.recompute()
r['assembly']=check(f.Shape);save();assert good(r['assembly'])
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_four_mounts.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithFourMounts.Shape)
r.update(passed=good(r['reload']),file=target.name,sha256=sha(target));save();A.closeDocument(d.Name)
