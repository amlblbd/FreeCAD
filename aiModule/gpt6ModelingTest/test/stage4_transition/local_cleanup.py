import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST))
import BPillarSurface
r={}
left=Part.Shape();left.read(str(WORK/'left_selective_44.9.brep'))
r['left_small_edges']=[dict(length=e.Length,center=list(e.CenterOfMass)) for e in sorted(left.Edges,key=lambda e:e.Length)[:10]]
save('local_cleanup',r)
left.fix(1e-7,1e-7,1e-5)
r['left_fixed']=info(left,True);left.exportBrep(str(WORK/'left_cleaned.brep'));save('local_cleanup',r)
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
patch=doc.ReferenceSTEP.Shape.common(Part.makeBox(9,8,3,A.Vector(203,-1,44.5)))
patch.exportBrep(str(WORK/'right_web_patch.brep'));r['right_patch']=info(patch,True);save('local_cleanup',r)
right=Part.Shape();right.read(str(WORK/'right_selective_47.5.brep'))
right=right.fuse(patch);right.exportBrep(str(WORK/'right_cleaned.brep'))
r['right_fixed']=info(right,True)
r['right_web_point_inside']=right.isInside(A.Vector(208,2,46),1e-6,False)
save('local_cleanup',r);A.closeDocument(doc.Name)
