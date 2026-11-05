import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST))
import BPillarSurface

assert json.loads((WORK/'integrate_trial.json').read_text())['final']['bop']=='passed'
assert json.loads((WORK/'verify_candidate.json').read_text())['passed']
assert json.loads((WORK/'verify_local_web.json').read_text())['passed']
stage3=TEST/'B_pillar_stage3.FCStd'
source_hash=hashlib.sha256(stage3.read_bytes()).hexdigest()
doc=A.openDocument(str(stage3))
doc.Label='B pillar - Stage 4 ear transition - geometry candidate'
doc.ReferenceSTEP.SourceFile=str(TEST.parent/'model/B pillar trim lower-0612.step')
group=doc.addObject('App::DocumentObjectGroup','Stage4Transition')
group.Label='Stage 4 - repaired ear transition (2.5 mm candidate)'
shape=Part.Shape();shape.read(str(WORK/'integrated_candidate.brep'))
final=doc.addObject('Part::Feature','TransitionRepairedBody');final.Shape=shape
final.Label='Repaired body - single solid, BOP passed'
final.addProperty('App::PropertyString','Validation','Audit')
final.Validation='2.5 mm geometry snapshot; local and whole BOP passed; rectangular holes clear. NOT linked to section parameters.'
final.addProperty('App::PropertyString','RepairIntervals','Audit')
final.RepairIntervals='Left Z40..44.9, Right Z40..47.5 mm. Reference-derived main walls, ear sidewalls and end plates.'
final.addProperty('App::PropertyFloat','NominalThickness','Audit');final.NominalThickness=2.5
for name in ['Validation','RepairIntervals','NominalThickness']:final.setEditorMode(name,1)
group.addObject(final)
templates=doc.addObject('App::DocumentObjectGroup','TransitionTemplates');templates.Label='Reference-derived plane templates';group.addObject(templates)
components=doc.addObject('App::DocumentObjectGroup','TransitionComponents');components.Label='Separate main walls / ear sidewalls / end plates';group.addObject(components)
role={134:'Right end plate with rectangular hole',138:'Left end plate with rectangular hole',
      159:'Right ear sidewall',249:'Left ear sidewall',166:'Right main sidewall',247:'Left main sidewall'}
for ix,label in role.items():
    face=doc.ReferenceSTEP.Shape.Faces[ix-1]
    base=doc.addObject('Part::Feature','TransitionPlane'+str(ix));base.Shape=face;base.Label=label+' - plane template';templates.addObject(base)
    obj=doc.addObject('Part::Extrusion','TransitionWall'+str(ix));obj.Base=base;obj.Dir=-face.normalAt(0,0)
    obj.LengthFwd=2.5;obj.Solid=True;obj.Label=label+' - independent source wall';components.addObject(obj)
locals_group=doc.addObject('App::DocumentObjectGroup','TransitionLocalChecks');locals_group.Label='Validated local Z40..55 candidates';group.addObject(locals_group)
for side,top in [('left',44.9),('right',47.5)]:
    sh=Part.Shape();sh.read(str(WORK/(side+'_candidate.brep')))
    obj=doc.addObject('Part::Feature','Local'+side.title());obj.Shape=sh;obj.Label=side.title()+' Z40..55 - validated';locals_group.addObject(obj)

web=Part.Shape();web.read(str(WORK/'right_web_template.brep'))
base=doc.addObject('Part::Feature','RightWebTemplate');base.Shape=web;base.Label='Right transition - rebuilt reference boundary';templates.addObject(base)
web=Part.Shape();web.read(str(WORK/'right_web_insert.brep'))
obj=doc.addObject('Part::Feature','RightWebFiller');obj.Shape=web;obj.Label='Right transition web - cropped vertical sweep 2.5 mm';components.addObject(obj)
obj.addProperty('App::PropertyString','Construction','Audit');obj.Construction='Reference Face153; C1 surface, reprojected boundary; vertical sweep -Z 2.5 mm; crop X207..221 Y-1..5 Z44.902786..47.402786. Not a normal offset.'
doc.recompute()
for obj in doc.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if final.ViewObject:final.ViewObject.Visibility=True
path=HERE/'B_pillar_stage4_transition.FCStd';doc.saveAs(str(path))
save('package_candidate',dict(file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                             geometry=info(final.Shape),status='saved',source_stage3_sha256=source_hash,
                             source_stage3_unchanged=hashlib.sha256(stage3.read_bytes()).hexdigest()==source_hash))
A.closeDocument(doc.Name)
