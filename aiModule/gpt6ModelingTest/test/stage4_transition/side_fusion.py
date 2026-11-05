import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,cap in [('right',134),('left',138)]:
    s=Part.Shape();s.read(str(WORK/('split_'+side+'.brep')))
    t=read('tab_solid_'+str(cap)+'.brep')
    row={'side':side,'body':info(s)}
    for name in ['fuse','cut','common']:
        result=getattr(s,name)(t);row[name]=info(result)
        result.exportBrep(str(WORK/(side+'_'+name+'.brep')))
    r.append(row);save('side_fusion',r)
