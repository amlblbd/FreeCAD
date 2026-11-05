import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r={}
a=Part.makeBox(10,10,10);b=Part.makeBox(10,10,10,A.Vector(5,0,0))
r['boxes']={name:info(getattr(a,name)(b)) for name in ['fuse','common','cut']}
save('boolean_probe',r)
s=Part.Shape();s.read(str(WORK/'loft_local.brep'))
t=read('tab_solid_134.brep')
for name,shape in [('body',s),('cap',t)]:
    verts,tris=shape.tessellate(.2)
    r[name]={'meshvol':sum(verts[a].dot(verts[b].cross(verts[c])) for a,b,c in tris)/6,
        'inside':[[p,shape.isInside(A.Vector(*p),1e-6,False)] for p in [[0,25,45],[0,26,45],[0,27,45],[0,0,45],[210,-20,46],[222,-5,42],[1000,1000,1000]]]}
    save('boolean_probe',r)
for name in ['fuse','common','cut']:
    r[name]=info(getattr(s,name)(t));save('boolean_probe',r)
