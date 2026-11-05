import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
r={'parts':{},'passed':False}
for ix in [134,138,159,249,166,247]:
    face=doc.ReferenceSTEP.Shape.Faces[ix-1]
    if not isinstance(face.Surface,Part.Plane):raise RuntimeError('Reference face mapping changed')
    part=face.extrude(face.normalAt(0,0)*-2.5)
    row=info(part,True);row['normal']=list(face.normalAt(0,0));r['parts'][ix]=row
    part.exportBrep(str(WORK/('part_'+str(ix)+'.brep')));save('prepare_parts',r)
    assert row['valid'] and row['closed'] and row['solids']==1 and row['bop']=='passed'
r['passed']=True;save('prepare_parts',r);A.closeDocument(doc.Name)
