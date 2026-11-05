import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for name in ['right_reference_corner_fixed','right_reference_corner_small']:
    for tol in [.001,.005,.02]:
        row=dict(source=name,tolerance=tol);r.append(row);save('sew_right_reference_corner',r)
        out=WORK/'right_reference_corner_sewn.brep'
        run=subprocess.run([kernel_executable(),str(WORK/(name+'.brep')),str(out),'sewonly',str(tol)],capture_output=True,text=True,timeout=180)
        row['sew']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
        if run.returncode:save('sew_right_reference_corner',r);continue
        q=Part.Shape();q.read(str(out));row['shells']=len(q.Shells)
        if len(q.Shells)!=1:save('sew_right_reference_corner',r);continue
        s=Part.makeSolid(q.Shells[0]);row['geometry']=info(s,True)
        if s.isValid() and s.isClosed() and row['geometry']['bop']=='passed':
            s.exportBrep(str(WORK/'right_reference_corner_ready.brep'));row['passed']=True;save('sew_right_reference_corner',r);break
        save('sew_right_reference_corner',r)
    if r[-1].get('passed'):break
