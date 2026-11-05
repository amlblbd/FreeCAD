import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'right_normal_seam_fixed.brep'))
f=s.Faces[124];g=s.Faces[130];r=[]
for reverse in [False,True]:
    a=f.copy();b=g.copy()
    if reverse:b.reverse()
    for tol in [0.,.00001,.001]:
        q=a.common(b,tol);r.append(dict(reverse=reverse,tolerance=tol,common_area=q.Area,faces=len(q.Faces),dist=a.distToShape(b)[0]))
        save('right_cap_overlap',r)
