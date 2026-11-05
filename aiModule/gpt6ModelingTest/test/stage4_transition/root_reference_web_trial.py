"""Extract reference-bounded front webs as a diagnostic for analytic sweep limits."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
ref=Part.Shape();ref.read(str(WORK/'reference_for_sampling.brep'))
r=[]
for side,x in [('left',-230),('right',195)]:
    row=dict(side=side);r.append(row);save('root_reference_web_trial',r)
    try:
        patch=ref.common(Part.makeBox(35,14,15,A.Vector(x,-4,40)))
        row['raw']=info(patch,True);row['surfaces']=[type(f.Surface).__name__ for f in patch.Faces]
        raw=WORK/(side+'_reference_web_raw.brep');patch.exportBrep(str(raw));save('root_reference_web_trial',r)
        for mode in ['measuredtolerance','sameparameter','continuity']:
            out=WORK/(side+'_reference_web_'+mode+'.brep')
            run=subprocess.run([kernel_executable(),str(raw),str(out),mode,'.005'],capture_output=True,text=True,timeout=180)
            row[mode]=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
            if run.returncode:save('root_reference_web_trial',r);continue
            q=Part.Shape();q.read(str(out));row[mode]['geometry']=info(q,True);save('root_reference_web_trial',r)
            if q.isValid() and len(q.Solids)==1 and row[mode]['geometry']['bop']=='passed':
                q.exportBrep(str(WORK/(side+'_reference_web_candidate.brep')));row['passed']=True;break
    except Exception as exc:row['error']=str(exc)
    save('root_reference_web_trial',r)
