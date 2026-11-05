import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for cut_y in [-4.,-6.,-1.,-3.]:
    s=Part.Shape();s.read(str(WORK/'split_left.brep'))
    top=44.9
    s=s.cut(Part.makeBox(600,cut_y+40,top-40,A.Vector(-300,-40,40)))
    clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
    for ix in [249,138,247]:
        p=Part.Shape();p.read(str(WORK/('part_'+str(ix)+'.brep')))
        s=s.fuse(p.common(clip))
    s=s.cut(hole_tool(138))
    row=dict(cut_y=cut_y,geometry=info(s),min_edge=min((e.Length for e in s.Edges),default=0))
    r.append(row);save('left_interface',r)
    if s.isValid() and len(s.Solids)==1 and s.Volume>3000:
        row['geometry']=info(s,True);save('left_interface',r)
        if row['geometry']['bop']=='passed':
            s.exportBrep(str(WORK/'left_finished.brep'));break
