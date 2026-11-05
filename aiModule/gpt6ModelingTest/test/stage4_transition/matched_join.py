import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,top in [('left',44.9),('right',47.5)]:
    for tolerance in [.001,.003]:
        row=dict(side=side,tolerance=tolerance,steps=[])
        try:
            s=Part.Shape();s.read(str(WORK/('split_'+side+'.brep')))
            s=s.cut(Part.makeBox(600,38,top-40,A.Vector(-300,-40,40)),tolerance)
            clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
            for ix in ([249,138,247] if side=='left' else [159,134,166]):
                p=Part.Shape();p.read(str(WORK/('part_'+str(ix)+'.brep')))
                if ix==134:
                    extra=p.copy();extra.translate(A.Vector(0,.25,0))
                    p=p.fuse(extra,tolerance).cut(hole_tool(ix),tolerance)
                s=s.fuse(p.common(clip,tolerance),tolerance)
                row['steps'].append(dict(part=ix,geometry=info(s)));save('matched_join',r+[row])
                if not s.isValid() or len(s.Solids)!=1:raise ValueError('Invalid fusion')
            s=s.cut(hole_tool(138 if side=='left' else 134),tolerance).removeSplitter()
            row['geometry']=info(s,True)
            row['web_inside']=s.isInside(A.Vector(-208 if side=='left' else 208,2,44 if side=='left' else 46),1e-6,False)
            if row['geometry']['bop']=='passed' and len(s.Solids)==1 and row['web_inside']:
                s.exportBrep(str(WORK/(side+'_matched.brep')))
                r.append(row);save('matched_join',r);break
        except Exception as exc:row['error']=str(exc)
        r.append(row);save('matched_join',r)
