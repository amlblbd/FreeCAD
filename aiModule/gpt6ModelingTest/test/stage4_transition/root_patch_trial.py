"""Identify analytic reference fillet regions; diagnostic, not an accepted repair."""
import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'));ref=doc.ReferenceSTEP.Shape
r=[]
for name,origin,size in [
 ('right_main',(202,-32,44.85),(8,33,2.90)),
 ('right_ear',(218,-15,44.55),(7,13,2.90)),
 ('left_main',(-209,-32,42.3),(9,33,2.92)),
 ('left_ear',(-225,-13,42.0),(6,14,2.90))]:
    row={'name':name};r.append(row);save('root_patch_trial',r)
    try:
        patch=ref.common(Part.makeBox(*size,A.Vector(*origin)))
        row['geometry']=info(patch,True)
        row['surfaces']=[dict(type=type(f.Surface).__name__,area=f.Area) for f in patch.Faces]
        patch.exportBrep(str(WORK/('root_'+name+'.brep')))
    except Exception as exc:row['error']=str(exc)
    save('root_patch_trial',r)
A.closeDocument(doc.Name)
