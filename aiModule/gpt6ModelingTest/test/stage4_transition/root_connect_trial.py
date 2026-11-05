import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for side,top,x,z in [('left',45.3,-204,44),('right',47.85,206,46)]:
    for front in [-1.9,-1.,0.]:
        row=dict(side=side,front=front);rows.append(row)
        try:
            a=Part.Shape();a.read(str(WORK/(side+'_root_assembly.brep')))
            a=a.common(Part.makeBox(600,40+front,20,A.Vector(-300,-40,39)))
            s=Part.Shape();s.read(str(WORK/('split_'+side+'.brep')))
            s=s.cut(Part.makeBox(600,38,top-40,A.Vector(-300,-40,40))).fuse(a)
            row['raw']=info(s,True);save('root_connect_trial',rows)
            if len(s.Solids)!=1:continue
            src=WORK/(side+'_root_connect_raw.brep');s.exportBrep(str(src))
            if not s.isValid() or row['raw']['bop']!='passed':
                out=WORK/(side+'_root_connect_healed.brep')
                run=subprocess.run([kernel_executable(),str(src),str(out),'both','.02'],capture_output=True,text=True,timeout=120)
                row['heal']=dict(code=run.returncode,stdout=run.stdout)
                if run.returncode:continue
                s=Part.Shape();s.read(str(out))
            row['final']=info(s,True);row['root_inside']=s.isInside(A.Vector(x,-20,z),1e-6,False)
            if s.isValid() and len(s.Solids)==1 and row['final']['bop']=='passed' and row['root_inside']:
                s.exportBrep(str(WORK/(side+'_root_connected.brep')));row['passed']=True
                save('root_connect_trial',rows);break
        except Exception as exc:row['error']=str(exc)
        save('root_connect_trial',rows)
save('root_connect_trial',rows)
