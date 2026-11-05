import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
q=Part.Shape();q.read(str(WORK/'right_repaired_trial.brep'));r.append(dict(name='right',geometry=info(q,True)));save('local_validate',r)
clip=Part.makeBox(600,80,15,A.Vector(-300,-40,40))
parts={}
for ix in [138,249,247]:
    q=Part.Shape();q.read(str(WORK/('part_'+str(ix)+'.brep')));parts[ix]=q.common(clip)
for order in [[247,249,138],[249,138,247],[138,247,249]]:
    s=Part.Shape();s.read(str(WORK/'left_front.brep'));row={'order':order,'steps':[]}
    for ix in order:
        s=s.fuse(parts[ix],1e-5)
        row['steps'].append(dict(part=ix,geometry=info(s)))
        if not s.Solids:break
    if s.Solids:
        s.exportBrep(str(WORK/('left_order_'+str(order[0])+'.brep')));row['final']=info(s,True)
    r.append(row);save('local_validate',r)
