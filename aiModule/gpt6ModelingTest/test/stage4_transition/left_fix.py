import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
s=Part.Shape();s.read(str(WORK/'left_front.brep'))
p=Part.Shape();p.read(str(WORK/'part_247.brep'))
clip=Part.makeBox(600,80,15,A.Vector(-300,-40,40));cut=p.common(clip)
r.append(dict(source=info(p),clipped=info(cut),far=[q.isInside(A.Vector(1000,1000,1000),1e-6,False) for q in [s,p,cut]]));save('left_fix',r)
for label,part in [('full',p),('clipped',cut)]:
    for tol in [0.,.001,.01]:
        row={'label':label,'tolerance':tol}
        try:
            fused=s.fuse(part,tol);row['geometry']=info(fused)
            if fused.Solids:
                fused.exportBrep(str(WORK/('left_main_'+label+'_'+str(tol)+'.brep')))
        except Exception as e:row['error']=str(e)
        r.append(row);save('left_fix',r)
