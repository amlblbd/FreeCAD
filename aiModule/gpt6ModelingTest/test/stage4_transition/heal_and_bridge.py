import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r={}
left=Part.Shape();left.read(str(WORK/'left_selective_44.9.brep'))
left.fix(.001,1e-7,.001)
left=left.removeSplitter()
left.exportBrep(str(WORK/'left_healed.brep'))
r['left']=info(left,True);save('heal_and_bridge',r)
for shift in [.25,.5]:
    right=Part.Shape();right.read(str(WORK/'right_selective_47.5.brep'))
    cap=read('tab_solid_134.brep');cap.translate(A.Vector(0,shift,0))
    result=right.fuse(cap).cut(hole_tool(134))
    row=dict(shift=shift,geometry=info(result,True),web_inside=result.isInside(A.Vector(208,2,46),1e-6,False))
    r.setdefault('right',[]).append(row);save('heal_and_bridge',r)
    if row['geometry']['bop']=='passed' and row['geometry']['solids']==1 and row['web_inside']:
        result.exportBrep(str(WORK/'right_bridged.brep'));break
