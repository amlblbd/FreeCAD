"""Freeze a usable engineering baseline without claiming local fusion succeeded."""
import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
source=HERE/'B_pillar_stage4_transition.FCStd'
expected='f5a345a11bbc8baf626c9d0f7febfe363d78a49d75659438f728f10a69e2cbe7'
assert hashlib.sha256(source.read_bytes()).hexdigest()==expected
d=A.openDocument(str(source));main=d.TransitionRepairedBody
main.Label='Stage 4 engineering baseline - known root deviations accepted'
for prop,value in {
    'EngineeringAcceptance':'User requested lower fitting accuracy to prioritize progress. Main solid reuses the previously validated whole body.',
    'KnownRootDeviation':'Historical root check: 7/8 interior witnesses missing, distances about 0.20..1.50 mm. This is a sample result, not a global error bound.',
    'IntegrationStatus':'New left/right local repairs are separate review objects, NOT fused into this main solid.',
    'NextStageBasis':'Use this closed whole body for downstream work. Exact reference fit and improved-ear integration remain deferred.'}.items():
    if prop not in main.PropertiesList:main.addProperty('App::PropertyString',prop,'EngineeringAcceptance')
    setattr(main,prop,value)
group=d.addObject('App::DocumentObjectGroup','EngineeringLocalRepairs')
group.Label='New local repairs - separate, not fused into main body'
for side,name,note in [
    ('Left','left_corner_join_fixed','343 material points consistent; local snapshot; not fused into main body.'),
    ('Right','right_seam_8_fixed','386 root points consistent; seam grid 12/300 mismatches, max sampled distance 2.832 mm; not fused into main body.')]:
    s=Part.Shape();s.read(str(WORK/(name+'.brep')))
    o=d.addObject('Part::Feature','Engineering'+side+'Local');o.Shape=s;o.Label=side+' local repair - separate review object'
    o.addProperty('App::PropertyString','Scope');o.Scope=note;group.addObject(o)
for o in d.Objects:
    if o.ViewObject:o.ViewObject.Visibility=False
if main.ViewObject:main.ViewObject.Visibility=True
d.recompute();target=HERE/'B_pillar_stage4_engineering.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();body=d.TransitionRepairedBody.Shape
r=dict(passed=False,scope='Engineering working baseline; strict fit and new-ear integration deferred',source_sha256=expected,file=target.name,geometry=info(body,True))
r['holes']={str(ix):sum(abs(s.Volume) for s in body.common(hole_tool(ix)).Solids) for ix in [138,134]}
r['locals']={side:info(d.getObject('Engineering'+side+'Local').Shape,True) for side in ['Left','Right']}
r['passed']=r['geometry']['valid'] and r['geometry']['closed'] and r['geometry']['solids']==1 and r['geometry']['bop']=='passed' and all(v<1e-6 for v in r['holes'].values()) and all(v['valid'] and v['closed'] and v['solids']==1 and v['bop']=='passed' for v in r['locals'].values())
r['sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
save('package_practical',r)
if r['passed']:
    Part.export([d.TransitionRepairedBody],str(HERE/'B_pillar_stage4_engineering.step'))
A.closeDocument(d.Name)
