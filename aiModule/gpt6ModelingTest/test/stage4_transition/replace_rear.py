import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
clip=Part.makeBox(600,80,15,A.Vector(-300,-40,40))
frontbox=Part.makeBox(600,45,15,A.Vector(-300,5,40))
for side,ids in [('right',[134,159,166]),('left',[138,249,247])]:
    s=Part.Shape();s.read(str(WORK/('split_'+side+'.brep')))
    front=s.common(frontbox);front.exportBrep(str(WORK/(side+'_front.brep')))
    parts=[]
    for ix in ids:
        q=Part.Shape();q.read(str(WORK/('part_'+str(ix)+'.brep')))
        parts.append(q.common(clip))
    native=parts[0].multiFuse(parts[1:]);native.exportBrep(str(WORK/(side+'_native.brep')))
    fusion=front.fuse(native);fusion.exportBrep(str(WORK/(side+'_repaired_trial.brep')))
    row={'side':side,'front':info(front),'native':info(native),'fusion':info(fusion)}
    row['gaps']=[dict(i=j,distance=front.distToShape(p)[0]) for j,p in enumerate(parts)]
    r.append(row);save('replace_rear',r)
