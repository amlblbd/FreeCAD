import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r={'sides':[],'passed':False}
for side,top,mode,precision in [('left',44.9,'small',.02),('right',47.5,'continuity',.001)]:
    source=WORK/(side+'_selective_'+str(top)+'.brep')
    if side=='right':
        s=Part.Shape();s.read(str(source));patch=Part.Shape();patch.read(str(WORK/'right_web_insert.brep'))
        s=s.fuse(patch).cut(hole_tool(134))
        assert s.isValid() and len(s.Solids)==1
        source=WORK/'right_with_web.brep';s.exportBrep(str(source))
    output=WORK/(side+'_candidate.brep')
    run=subprocess.run([kernel_executable(),str(source),str(output),mode,str(precision)],capture_output=True,text=True,timeout=300)
    row=dict(side=side,precision=precision,mode=mode,returncode=run.returncode,stdout=run.stdout,stderr=run.stderr)
    r['sides'].append(row);save('finalize_locals',r)
    if run.returncode:raise RuntimeError('Kernel repair failed: '+side)
    s=Part.Shape();s.read(str(output));row['geometry']=info(s,True);save('finalize_locals',r)
    assert row['geometry']['valid'] and row['geometry']['closed'] and row['geometry']['solids']==1 and row['geometry']['bop']=='passed'
r['passed']=True;save('finalize_locals',r)
