"""Collapse only measured near-zero-area two-edge strips introduced by support splitting."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'right_reference_corner_fixed.brep'));r=dict(passed=False,removed=[],trials=[]);keep=[]
for i,f in enumerate(s.Faces,1):
    if len(f.Edges)==2 and abs(f.Area)<2e-6:
        a,b=f.Edges
        error=max(Part.Vertex(p).distToShape(b)[0] for p in a.discretize(Number=21))
        error=max(error,max(Part.Vertex(p).distToShape(a)[0] for p in b.discretize(Number=21)))
        if error<.00001:r['removed'].append(dict(face=i,area=f.Area,max_edge_separation=error));continue
    keep.append(f)
raw=WORK/'right_corner_without_strips.brep';Part.makeCompound(keep).exportBrep(str(raw));save('remove_right_corner_slivers',r)
for tol in [.00001,.001,.005]:
    row=dict(tolerance=tol);r['trials'].append(row);out=WORK/'right_corner_without_strips_sewn.brep'
    p=subprocess.run([kernel_executable(),str(raw),str(out),'sewonly',str(tol)],capture_output=True,text=True,timeout=120)
    row['sew']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('remove_right_corner_slivers',r)
    if p.returncode:continue
    q=Part.Shape();q.read(str(out));row['shells']=len(q.Shells)
    if len(q.Shells)!=1:continue
    body=Part.makeSolid(q.Shells[0]);row['geometry']=info(body,True)
    if row['geometry']['bop']!='passed':
        braw=WORK/'right_corner_strip_solid.brep';bout=WORK/'right_corner_strip_small.brep';body.exportBrep(str(braw))
        p=subprocess.run([kernel_executable(),str(braw),str(bout),'small','.001'],capture_output=True,text=True,timeout=120)
        row['small']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr)
        if not p.returncode:body=Part.Shape();body.read(str(bout));row['after_small']=info(body,True)
    row['final']=info(body,True)
    if body.isValid() and body.isClosed() and len(body.Solids)==1 and row['final']['bop']=='passed':
        body.exportBrep(str(WORK/'right_reference_corner_ready.brep'));r['passed']=True;save('remove_right_corner_slivers',r);break
    save('remove_right_corner_slivers',r)
