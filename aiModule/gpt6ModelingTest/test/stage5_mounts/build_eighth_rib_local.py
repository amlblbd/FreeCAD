import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import TransverseRib,MountUnion,EighthRib
r=dict(passed=False)
def save():(W/'build_eighth_rib_local.json').write_text(json.dumps(r,indent=2))
def check(s):
    s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
    return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),volume=s.Volume,bop='passed')
d=A.newDocument('TypicalRib');o=EighthRib.create(d,json.loads((H/'eighth_rib_profile.json').read_text()));d.recompute();r['rib']=check(o.Shape);save()
v=o.Shape.Volume;o.Thickness=1.2;d.recompute();r['thickness_trial']=check(o.Shape);assert abs(o.Shape.Volume/v-1.2)<1e-6;o.Thickness=1.;d.recompute()
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
bb=o.Shape.BoundBox
box=Part.makeBox(bb.XLength+10,75,6,A.Vector(bb.XMin-5,-35,273.878517));shell=s.common(box)
support=d.addObject('Part::Feature','LocalSupportShell');support.Shape=shell
r['contact_volume']=shell.common(o.Shape).Volume;assert r['contact_volume']>1
f=d.addObject('PartDesign::FeaturePython','RibWithLocalShell');MountUnion.Union(f);f.Base=support;f.Tool=o;d.recompute();r['local_union']=check(f.Shape);save()
ref=Part.Shape();ref.read(str(W/'eighth_rib_reference_face.brep'))
lines=lambda s:[[list(p) for p in e.discretize(Number=12)] for e in s.Edges]
(W/'eighth_rib_comparison.json').write_text(json.dumps(dict(reference=lines(ref),model=lines(o.Shape),support=lines(shell))))
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_eighth_rib_local.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.RibWithLocalShell.Shape);A.closeDocument(d.Name)
r.update(passed=True,file=target.name,sha256=hashlib.sha256(target.read_bytes()).hexdigest());save()
