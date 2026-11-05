import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,top,cut_y,shift in [('left',44.9,2.,0),('left',44.9,2.5,0),('right',47.5,-2.,.25)]:
    if side=='left' and any(x['side']=='left' and x.get('geometry',{}).get('bop')=='passed' and x['geometry']['solids']==1 for x in r):continue
    s=Part.Shape();s.read(str(WORK/('split_'+side+'.brep')))
    s=s.cut(Part.makeBox(600,cut_y+40,top-40,A.Vector(-300,-40,40)))
    clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
    row=dict(side=side,cut_y=cut_y,plate_extension=shift,steps=[])
    for ix in ([249,138,247] if side=='left' else [159,134,166]):
        part=Part.Shape();part.read(str(WORK/('part_'+str(ix)+'.brep')))
        if ix==134 and shift:
            extra=part.copy();extra.translate(A.Vector(0,shift,0))
            part=part.fuse(extra).cut(hole_tool(ix))
            row['extended_cap']=info(part,True)
            part.exportBrep(str(WORK/'right_extended_cap.brep'))
        s=s.fuse(part.common(clip))
        row['steps'].append(dict(part=ix,geometry=info(s)));save('role_join_trial',r+[row])
        if not s.isValid() or len(s.Solids)!=1:break
    if s.isValid() and len(s.Solids)==1 and s.Volume>3000:
        s=s.cut(hole_tool(138 if side=='left' else 134))
        row['geometry']=info(s,True)
        row['web_inside']=s.isInside(A.Vector(-208 if side=='left' else 208,2,44 if side=='left' else 46),1e-6,False)
        s.exportBrep(str(WORK/(side+'_role_join.brep')))
    r.append(row);save('role_join_trial',r)
