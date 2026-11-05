import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,ids,top in [('left',[249,138,247],44.9),('right',[159,134,166],47.5)]:
    source=Part.Shape();source.read(str(WORK/('split_'+side+'.brep')))
    remove=Part.makeBox(600,REAR_CUT_Y+40,top-40,A.Vector(-300,-40,40))
    s=source.cut(remove)
    row={'side':side,'top':top,'front':info(s),'steps':[]};save('selective_trial',r+[row])
    clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
    for ix in ids:
        p=Part.Shape();p.read(str(WORK/('part_'+str(ix)+'.brep')))
        s=s.fuse(p.common(clip))
        row['steps'].append(dict(part=ix,geometry=info(s)));save('selective_trial',r+[row])
        if not s.Solids:break
    if s.Solids and s.isValid():
        s=s.cut(hole_tool(138 if side=='left' else 134))
        s.exportBrep(str(WORK/(side+'_selective_'+str(top)+'.brep')))
        row['final']=info(s,True)
    r.append(row);save('selective_trial',r)
