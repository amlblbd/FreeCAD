import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H));import ObliqueRib,ObliqueTransition,TransverseRib,TenthRib,MountUnion
r=dict(passed=False)
d=A.openDocument(str(H/'B_pillar_stage5_oblique_local.FCStd'))
t=d.addObject('PartDesign::FeaturePython','ObliqueTransition');ObliqueTransition.Transition(t);d.recompute()
def check(s):
 s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
 return dict(valid=True,closed=True,solids=1,volume=s.Volume)
r['transition']=check(t.Shape)
t.EndOverlap=.5;d.recompute();check(t.Shape);t.EndOverlap=.4;d.recompute()
h=TenthRib.create(d,json.loads((H/'tenth_rib_profile.json').read_text()));d.recompute()
r['oblique_overlap']=t.Shape.common(d.ObliqueRib.Shape).Volume;r['horizontal_overlap']=t.Shape.common(h.Shape).Volume
assert min(r['oblique_overlap'],r['horizontal_overlap'])>.01
s=d.ObliqueRib.Shape.fuse(t.Shape).fuse(h.Shape);r['connected_ribs']=check(s)
f=d.addObject('Part::Feature','ConnectedRibs');f.Shape=s
for o in d.Objects:
 if o.ViewObject:o.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
p=H/'B_pillar_stage5_oblique_transition_local.FCStd';d.saveAs(str(p));A.closeDocument(d.Name)
d=A.openDocument(str(p));d.recompute();r['reload']=check(d.ConnectedRibs.Shape);A.closeDocument(d.Name)
r.update(passed=True,file=p.name,scope='Local rib-to-rib connection; shell and whole assembly pending')
(H/'oblique_transition_validation.json').write_text(json.dumps(r,indent=2))
