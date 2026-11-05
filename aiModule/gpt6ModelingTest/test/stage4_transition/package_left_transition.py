"""Save the verified left local transition; explicitly not a whole-body delivery."""
import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
left=json.loads((WORK/'verify_left_transition.json').read_text());assert left['passed']
path=WORK/'left_corner_join_fixed.brep'
assert hashlib.sha256(path.read_bytes()).hexdigest()==left['candidate_sha256']
s=Part.Shape();s.read(str(path));d=A.newDocument('LeftEarTransitionVerified')
body=d.addObject('Part::Feature','LeftTransition');body.Shape=s;body.Label='Left ear transition Z40..55 - local checks passed'
body.addProperty('App::PropertyString','Validation');body.Validation='343 bidirectional reference probes: 0 missing, 0 extra; holes clear; Z44 and Z44.84: one exterior and one hole loop; BOP passed.'
body.addProperty('App::PropertyString','Scope');body.Scope='Left local geometric snapshot only. Whole body and right transition not accepted. Not linked to section parameters.'
body.addProperty('App::PropertyString','CornerConstruction');body.CornerConstruction='Reference-bounded corner x[-230,-195], y[-4,10], z[40,55]; C1 support repair and measured edge tolerances <=0.02 mm. Analytic reconstructed rear roots and walls retained.'
group=d.addObject('App::DocumentObjectGroup','Construction');group.Label='Construction components - hidden'
for name,label in [('part_247','Main sidewall'),('part_249','Ear sidewall'),('part_138','End plate'),('left_reference_corner_fixed','Reference-bounded spatial corner')]:
    q=Part.Shape();q.read(str(WORK/(name+'.brep')))
    o=d.addObject('Part::Feature','Component'+name.replace('_',''));o.Label=label;o.Shape=q;group.addObject(o)
    if o.ViewObject:o.ViewObject.Visibility=False
d.recompute();target=HERE/'B_pillar_stage4_left_transition_verified.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();check=info(d.LeftTransition.Shape,True)
r=dict(passed=check['valid'] and check['closed'] and check['solids']==1 and check['bop']=='passed',scope='Left local only; full body pending',file=target.name,sha256=hashlib.sha256(target.read_bytes()).hexdigest(),reload=check,local_gate=left)
save('package_left_transition',r);A.closeDocument(d.Name)
