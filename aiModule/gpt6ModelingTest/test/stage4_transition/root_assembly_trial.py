import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for side,ids,top,z,x in [('left',[138,247,249],45.3,44,-204),('right',[134,166,159],47.85,46,206)]:
    row=dict(side=side,steps=[]);rows.append(row)
    try:
        clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
        s=None
        for name in ['sweep_'+side+'_main']+['part_'+str(i) for i in ids]+['sweep_'+side+'_ear']:
            p=Part.Shape();p.read(str(WORK/(name+'.brep')));p=p.common(clip)
            s=p if s is None else s.fuse(p)
            row['steps'].append(dict(name=name,geometry=info(s,True),root_inside=s.isInside(A.Vector(x,-20,z),1e-6,False)))
            save('root_assembly_trial',rows)
            if not s.Solids:raise RuntimeError('Empty assembly')
        s.exportBrep(str(WORK/(side+'_root_assembly.brep')))
        source=Part.Shape();source.read(str(WORK/('split_'+side+'.brep')))
        source=source.cut(Part.makeBox(600,38,top-40,A.Vector(-300,-40,40)))
        s=source.fuse(s);row['joined']=info(s,True)
        row['root_inside']=s.isInside(A.Vector(x,-20,z),1e-6,False)
        s.exportBrep(str(WORK/(side+'_root_assembly_joined.brep')))
    except Exception as exc:row['error']=str(exc)
    save('root_assembly_trial',rows)
