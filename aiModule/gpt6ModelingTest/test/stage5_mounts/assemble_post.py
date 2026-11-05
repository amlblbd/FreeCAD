import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def check(s):
    try:s.check(True);bop='passed'
    except Exception as e:bop=str(e)
    return dict(valid=s.isValid(),closed=s.isClosed(),solids=len(s.Solids),faces=len(s.Faces),bop=bop)
def good(q):return q['valid'] and q['closed'] and q['solids']==1 and q['bop']=='passed'
r=dict(passed=False)
def save():(W/'assemble_post.json').write_text(json.dumps(r,indent=2))
base=json.loads((H/'validation_asymmetric.json').read_text());local=json.loads((W/'build_post_local.json').read_text())
assert base['passed'] and local['passed'];source=H/base['file'];assert sha(source)==base['sha256']
assert sha(H/local['file'])==local['sha256']
r.update(input_sha256=sha(source),local_sha256=local['sha256'],module_sha256=sha(H/'ClipPost.py'));save()
d=A.openDocument(str(source));seat=d.AsymmetricMount;seat.Label='Right lower asymmetric mounting seat body'
o=ClipPost.create(d,seat);o.Label='Forward cruciform locating post - linked to seat';d.recompute()
f=d.addObject('PartDesign::FeaturePython','ShellWithPost');MountUnion.Union(f);f.Base=d.ShellWithFourMounts;f.Tool=o
f.Label='Stage 5 - four seats and forward locating post';d.recompute()
r['assembly']=check(f.Shape);save();assert good(r['assembly'])
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_forward_post.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.ShellWithPost.Shape)
seat=d.AsymmetricMount;o=d.ForwardPost;s=d.ShellWithPost.Shape
r['root_filled']=s.isInside(A.Vector(o.DatumX.Value,o.DatumY.Value+1.25,o.DatumZ.Value),1e-7,True)
r['keyhole_clear']=not s.isInside(A.Vector(seat.DatumX.Value,seat.DatumY.Value+1.25,seat.DatumZ.Value+seat.HoleHeight.Value),1e-7,True)
r.update(passed=good(r['reload']) and r['root_filled'] and r['keyhole_clear'],file=target.name,sha256=sha(target));save();A.closeDocument(d.Name)
