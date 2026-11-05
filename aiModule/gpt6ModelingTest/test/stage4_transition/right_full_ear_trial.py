"""Test a reference-bounded right ear across the problematic rear/front join."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=dict(passed=False,steps=[]);save('right_full_ear_trial',r)
def readwork(name):
    s=Part.Shape();s.read(str(WORK/(name+'.brep')));return s
def helper(s,name,mode,tol):
    raw=WORK/(name+'_raw.brep');out=WORK/(name+'.brep');s.exportBrep(str(raw))
    p=subprocess.run([kernel_executable(),str(raw),str(out),mode,str(tol)],capture_output=True,text=True,timeout=180)
    r['steps'].append(dict(name=name,mode=mode,code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('right_full_ear_trial',r)
    if p.returncode:raise RuntimeError(name+' failed')
    return readwork(name)
box=Part.makeBox(35,50,15,A.Vector(195,-40,40))
ref=readwork('reference_for_sampling');s=helper(ref.common(box),'right_full_ear_c1','continuity',.005)
s=helper(s,'right_full_ear_parameters','measuredtolerance',.03)
faces=[];r['removed']=[]
for ix,f in enumerate(s.Faces,1):
    if len(f.Edges)==2 and abs(f.Area)<2e-6:
        a,b=f.Edges;error=max(Part.Vertex(p).distToShape(b)[0] for p in a.discretize(Number=21));error=max(error,max(Part.Vertex(p).distToShape(a)[0] for p in b.discretize(Number=21)))
        if error<.00001:r['removed'].append(dict(face=ix,area=f.Area,max_edge_separation=error));continue
    faces.append(f)
q=helper(Part.makeCompound(faces),'right_full_ear_sewn','sewonly',.001)
if len(q.Shells)!=1:raise RuntimeError('Expected one shell')
s=helper(Part.makeSolid(q.Shells[0]),'right_full_ear_small','small',.005)
exe=WORK/json.loads((WORK/'right_smoother_build.json').read_text())['executable'];out=WORK/'right_full_ear_smooth.brep'
p=subprocess.run([str(exe),str(WORK/'right_full_ear_small.brep'),str(out),'.001'],capture_output=True,text=True,timeout=120)
r['smooth']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('right_full_ear_trial',r)
if p.returncode:raise RuntimeError('Bounded curve smoothing failed')
s=readwork('right_full_ear_smooth');r['ear']=info(s,True);save('right_full_ear_trial',r)
if r['ear']['bop']!='passed':raise RuntimeError('Ear BOP failed')
body=readwork('split_right').cut(box).fuse(s);r['joined']=info(body,True);save('right_full_ear_trial',r)
if not body.isValid() or len(body.Solids)!=1:raise RuntimeError('Right ear connection failed')
body=helper(body,'right_full_ear_connected','measuredtolerance',.02)
r['final']=info(body,True);r['passed']=body.isValid() and body.isClosed() and len(body.Solids)==1 and r['final']['bop']=='passed';save('right_full_ear_trial',r)
