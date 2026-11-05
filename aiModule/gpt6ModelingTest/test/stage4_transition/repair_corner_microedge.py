import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for tol in [.005,.02]:
    row=dict(tolerance=tol);r.append(row)
    out=WORK/'right_corner_microedge.brep'
    p=subprocess.run([kernel_executable(),str(WORK/'right_corner_strip_solid.brep'),str(out),'small',str(tol)],capture_output=True,text=True,timeout=180)
    row['repair']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr)
    if p.returncode==0:
        s=Part.Shape();s.read(str(out));row['geometry']=info(s,True)
        row['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and row['geometry']['bop']=='passed'
        if row['passed']:s.exportBrep(str(WORK/'right_reference_corner_ready.brep'));save('repair_corner_microedge',r);break
    save('repair_corner_microedge',r)
