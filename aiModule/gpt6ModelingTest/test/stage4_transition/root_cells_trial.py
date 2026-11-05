"""Audit boolean partition cells and assemble their exposed boundary explicitly."""
import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for side,x,z in [('right',206,46),('left',-204,44)]:
    row=dict(side=side);rows.append(row);save('root_cells_trial',rows)
    try:
        s=Part.Shape();s.read(str(WORK/(side+'_candidate.brep')))
        p=Part.Shape();p.read(str(WORK/('sweep_'+side+'_main.brep')))
        cells,mapping=s.generalFuse([p])
        row['partition']=info(cells,True);row['mapping']=[len(m) for m in mapping]
        row['cells']=[dict(geometry=info(c),root_inside=c.isInside(A.Vector(x,-20,z),1e-6,False)) for c in cells.Solids]
        save('root_cells_trial',rows)
        faces={}
        for c in cells.Solids:
            for f in c.Faces:
                key=f.hashCode();faces.setdefault(key,[]).append(f)
        exterior=[fs[0] for fs in faces.values() if len(fs)==1]
        row['face_incidence']={str(n):sum(len(fs)==n for fs in faces.values()) for n in [1,2,3]}
        sh=Part.makeCompound(exterior);sh.sewShape();row['shells']=len(sh.Shells)
        s=Part.makeSolid(sh.Shells[0]);row['result']=info(s,True)
        row['root_inside']=s.isInside(A.Vector(x,-20,z),1e-6,False)
        s.exportBrep(str(WORK/(side+'_root_cells.brep')))
    except Exception as exc:row['error']=str(exc)
    save('root_cells_trial',rows)
