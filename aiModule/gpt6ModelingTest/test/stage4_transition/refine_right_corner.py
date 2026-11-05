import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for name in ['right_reference_corner_fixed','right_reference_corner_small']:
    row=dict(source=name);r.append(row)
    try:
        s=Part.Shape();s.read(str(WORK/(name+'.brep')));s=s.removeSplitter();row['refined']=info(s,True)
        raw=WORK/'right_corner_refined_raw.brep';out=WORK/'right_corner_refined_fixed.brep';s.exportBrep(str(raw));save('refine_right_corner',r)
        run=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.02'],capture_output=True,text=True,timeout=120)
        row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
        if run.returncode==0:
            s=Part.Shape();s.read(str(out));row['final']=info(s,True)
            row['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and row['final']['bop']=='passed'
            if row['passed']:s.exportBrep(str(WORK/'right_reference_corner_ready.brep'));save('refine_right_corner',r);break
    except Exception as exc:row['error']=str(exc)
    save('refine_right_corner',r)
