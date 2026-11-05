import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for source,mode,precision in [('right_bridge_cropped_vertical','continuity',.001),('left_selective_44.9','small',.001),('left_selective_44.9','small',.01),('left_selective_44.9','small',.02)]:
    name=source+'_healed_'+str(precision)
    row=dict(source=source,mode=mode,precision=precision);r.append(row);save('kernel_heal_trial',r)
    try:
        run=subprocess.run([str(WORK/'kernel_heal.exe'),str(WORK/(source+'.brep')),str(WORK/(name+'.brep')),mode,str(precision)],capture_output=True,text=True,timeout=300)
        row.update(returncode=run.returncode,stdout=run.stdout,stderr=run.stderr);save('kernel_heal_trial',r)
        if run.returncode:continue
        s=Part.Shape();s.read(str(WORK/(name+'.brep')));row['geometry']=info(s,True)
        row['far_outside']=s.isInside(A.Vector(300,100,100),1e-6,False)
        if source.startswith('right'):row['covers']=s.isInside(A.Vector(208,2,46),1e-6,False)
    except Exception as exc:row['error']=str(exc)
    save('kernel_heal_trial',r)
