"""Integrate independently checked normal-web assemblies into the retained body."""
import sys,os,subprocess,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
gate=json.loads((WORK/'sample_normal_roots.json').read_text())
if not gate.get('passed'):raise RuntimeError('Local fit, holes and sections must pass before integration')
for side in gate['sides']:
    path=WORK/(side['side']+'_normal_web_connected.brep')
    if hashlib.sha256(path.read_bytes()).hexdigest()!=side['candidate_sha256']:raise RuntimeError('Local gate is stale')
body=Part.Shape();body.read(str(WORK/'split_full_source.brep'))
r=dict(passed=False,steps=[]);save('integrate_normal_roots',r)
right_trials=json.loads((WORK/'connect_right_normal_web.json').read_text())
right_seam=next(q['seam'] for q in right_trials if q.get('passed'))
for side,x,top in [('left',-300,45.3),('right',180,47.85)]:
    name='left_normal_web_assembly' if side=='left' else 'right_normal_web_final_assembly'
    seam=10. if side=='left' else right_seam
    assembly=Part.Shape();assembly.read(str(WORK/(name+'.brep')))
    cut=Part.makeBox(120,40+seam,top-40,A.Vector(x,-40,40))
    body=body.cut(cut).fuse(assembly)
    row=dict(side=side,seam=seam,geometry=info(body));r['steps'].append(row);save('integrate_normal_roots',r)
    if not body.isValid() or len(body.Solids)!=1:raise RuntimeError('Whole-body join failed at '+side)
body=body.cut(hole_tool(138)).cut(hole_tool(134));r['raw']=info(body,True);save('integrate_normal_roots',r)
raw=WORK/'integrated_root_raw.brep';out=WORK/'integrated_root_candidate.brep';body.exportBrep(str(raw))
if 'GeomAbs_C0' in r['raw']['bop']:
    divided=WORK/'integrated_root_continuity.brep'
    p=subprocess.run([kernel_executable(),str(raw),str(divided),'continuity','.005'],capture_output=True,text=True,timeout=300)
    r['continuity']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('integrate_normal_roots',r)
    if p.returncode:raise RuntimeError('Continuity repair failed')
    raw=divided
p=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.005'],capture_output=True,text=True,timeout=300)
r['repair']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('integrate_normal_roots',r)
if p.returncode:raise RuntimeError('Bounded parameter repair failed')
body=Part.Shape();body.read(str(out));r['final']=info(body,True)
r['passed']=body.isValid() and body.isClosed() and len(body.Solids)==1 and r['final']['bop']=='passed'
r['candidate_sha256']=hashlib.sha256(out.read_bytes()).hexdigest();save('integrate_normal_roots',r)
