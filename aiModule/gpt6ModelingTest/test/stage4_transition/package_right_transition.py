"""Package the right local only after both material gates pass."""
import sys, os, hashlib
sys.path.insert(0, os.environ['BPILLAR_TRANSITION'])
from common import *
path=WORK/'right_seam_8_fixed.brep'
sha=hashlib.sha256(path.read_bytes()).hexdigest()
gates={}
for name in ['verify_right_seam_8','verify_right_seam_8_boundary']:
    gate=json.loads((WORK/(name+'.json')).read_text())
    assert gate['passed'], name
    assert gate['sides'][0]['candidate_sha256']==sha, name
    gates[name]=gate
s=Part.Shape(); s.read(str(path))
d=A.newDocument('RightEarTransitionVerified')
o=d.addObject('Part::Feature','RightTransition'); o.Shape=s
o.Label='Right ear transition Z40..55 - local checks passed'
o.addProperty('App::PropertyString','Scope'); o.Scope='Right local geometric snapshot; whole-body integration and parameter linkage pending.'
o.addProperty('App::PropertyString','Validation'); o.Validation='386 root/web and 300 seam material probes; zero missing/extra required. Clear hole, two section loops, enhanced BOP required.'
o.addProperty('App::PropertyString','Construction'); o.Construction='Reference spatial corner trimmed at Y8; reconstructed rear walls and roots retained; bounded corner edge interpolation <=0.001 mm.'
d.recompute(); target=HERE/'B_pillar_stage4_right_transition_verified.FCStd'
d.saveAs(str(target)); A.closeDocument(d.Name)
d=A.openDocument(str(target)); d.recompute(); check=info(d.RightTransition.Shape,True)
r=dict(passed=check['valid'] and check['closed'] and check['solids']==1 and check['bop']=='passed',scope='Right local only; whole body pending',file=target.name,sha256=hashlib.sha256(target.read_bytes()).hexdigest(),reload=check,gates=gates)
save('package_right_transition',r); A.closeDocument(d.Name)
