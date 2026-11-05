import sys,os,time
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST))
import BPillarSurface

doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
ref=doc.ReferenceSTEP.Shape
out={'parts':{},'booleans':[]}
body=band(40.,55.);body.exportBrep(str(WORK/'band_40_55.brep'))
out['body']=info(body);save('local_trial',out)
parts={}
for ix in [134,138,159,249,166,247]:
    f=ref.Faces[ix-1];n=f.normalAt(0,0)
    s=f.extrude(n*-2.5)
    s.exportBrep(str(WORK/('part_'+str(ix)+'.brep')))
    parts[ix]=s;out['parts'][ix]=info(s,True);save('local_trial',out)
for name,shape in [('disjoint',Part.makeBox(1,1,1,A.Vector(300,0,40))),
                   ('ear134',parts[134]),('clip',Part.makeBox(600,50,15,A.Vector(-300,0,40)))]:
    row={'name':name};start=time.time()
    try:
        result=body.common(shape) if name=='clip' else body.fuse(shape)
        row.update(info(result));result.exportBrep(str(WORK/(name+'.brep')))
    except Exception as e:row['error']=str(e)
    row['seconds']=time.time()-start;out['booleans'].append(row);save('local_trial',out)
A.closeDocument(doc.Name)
