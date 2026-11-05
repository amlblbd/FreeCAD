"""Test seams above the fillet, with source topology repaired before booleans."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
def load(name):
    s=Part.Shape();s.read(str(WORK/(name+'.brep')));return s
def heal(s,name):
    src=WORK/(name+'_raw.brep');out=WORK/(name+'.brep');s.exportBrep(str(src))
    run=subprocess.run([kernel_executable(),str(src),str(out),'both','.02'],capture_output=True,text=True,timeout=180)
    if run.returncode:raise RuntimeError('Healing failed: '+run.stdout)
    return load(name)
for side,ids,z,x in [('left',[138,247,249],44,-204),('right',[134,166,159],46,206)]:
    source=load('split_'+side)
    try:source=heal(source,side+'_source_prehealed')
    except Exception as exc:rows.append(dict(side=side,source_error=str(exc)));save('root_boundary_trial',rows);continue
    for top in [50.,48.]:
        row=dict(side=side,top=top,source=info(source,True));rows.append(row)
        try:
            clip=Part.makeBox(600,38.1,top-40,A.Vector(-300,-40,40))
            s=load('sweep_'+side+'_main')
            for name in ['part_'+str(i) for i in ids]+['sweep_'+side+'_ear']:
                s=s.fuse(load(name).common(clip))
            s=s.common(clip);row['assembly']=info(s,True)
            keep=source.cut(Part.makeBox(600,38,top-40,A.Vector(-300,-40,40)))
            row['keep']=info(keep,True);save('root_boundary_trial',rows)
            s=keep.fuse(s);row['join']=info(s,True);save('root_boundary_trial',rows)
            if len(s.Solids)!=1:continue
            if not s.isValid() or row['join']['bop']!='passed':s=heal(s,side+'_boundary_healed')
            row['final']=info(s,True);row['root_inside']=s.isInside(A.Vector(x,-20,z),1e-6,False)
            if s.isValid() and len(s.Solids)==1 and row['final']['bop']=='passed' and row['root_inside']:
                s.exportBrep(str(WORK/(side+'_boundary_candidate.brep')));row['passed']=True
                save('root_boundary_trial',rows);break
        except Exception as exc:row['error']=str(exc)
        save('root_boundary_trial',rows)
save('root_boundary_trial',rows)
