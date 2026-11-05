import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *

s=Part.Shape();s.read(str(WORK/'split_whole.brep'))
verts,tris=s.tessellate(0.2)
vol=sum(verts[a].dot(verts[b].cross(verts[c])) for a,b,c in tris)/6
r={'triangulated_signed_volume':vol,'analytic_volume':s.Volume,'trials':[]}
save('orientation_probe',r)
t=read('tab_solid_134.brep')
for mode in ['as_is','reversed']:
    q=s.copy()
    if mode=='reversed':q.reverse()
    row={'mode':mode,'inside_far':q.isInside(A.Vector(10000,10000,10000),1e-6,False)}
    try:
        sh=q.fuse(t);row['fuse']=info(sh);sh.exportBrep(str(WORK/('orientation_'+mode+'.brep')))
    except Exception as e:row['error']=str(e)
    r['trials'].append(row);save('orientation_probe',r)
