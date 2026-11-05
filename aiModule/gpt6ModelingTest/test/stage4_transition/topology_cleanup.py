import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r={}
left=Part.Shape();left.read(str(WORK/'left_selective_44.9.brep'))
short=[e for e in left.Edges if e.Length<.001 and len(e.Vertexes)==2]
r['collapsed']=[dict(length=e.Length,point=list(e.CenterOfMass)) for e in short]
pairs=[]
for e in short:
    a,b=e.Vertexes
    mid=Part.Vertex((a.Point+b.Point)*.5)
    pairs.extend([(a,mid),(b,mid)])
try:
    left=left.removeShape(short).replaceShape(pairs)
    left.fix(.001,1e-7,.002)
    left.exportBrep(str(WORK/'left_collapsed.brep'))
    r['left']=info(left,True)
except Exception as exc:r['left_error']=str(exc)
save('topology_cleanup',r)
patch=Part.Shape();patch.read(str(WORK/'right_web_patch.brep'))
patch=patch.toNurbs();patch.fix(1e-6,1e-7,1e-4)
r['patch']=info(patch,True);patch.exportBrep(str(WORK/'right_nurbs_patch.brep'));save('topology_cleanup',r)
if r['patch']['bop']=='passed':
    right=Part.Shape();right.read(str(WORK/'right_selective_47.5.brep'))
    right=right.fuse(patch)
    r['right']=info(right,True);right.exportBrep(str(WORK/'right_nurbs_join.brep'));save('topology_cleanup',r)
