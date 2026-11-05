"""Bidirectional reference probes plus local holes/sections for the normal-web route."""
import sys,os,subprocess,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=dict(passed=False,sides=[])
previous=json.loads((WORK/'sample_extended_roots.json').read_text())
web=json.loads((WORK/'verify_local_web.json').read_text())
for side in ['left','right']:
    path=WORK/(side+'_normal_web_connected.brep');row=dict(side=side);r['sides'].append(row);save('sample_normal_roots',r)
    if not path.exists():row['error']='Candidate not available';continue
    s=Part.Shape();s.read(str(path));row['geometry']=info(s,True);row['candidate_sha256']=hashlib.sha256(path.read_bytes()).hexdigest();save('sample_normal_roots',r)
    if not s.isValid() or len(s.Solids)!=1:row['error']='Invalid candidate';continue
    ps=[tuple(w['point']) for data in previous if data['side']==side for w in data['samples']]
    ps += [tuple(w['point']) for data in web['sides'] if data['side']==side for w in data['web']]
    ps=sorted(set(ps));pointpath=WORK/(side+'_normal_root_samples.txt');pointpath.write_text('\n'.join(' '.join(map(str,p)) for p in ps))
    run=subprocess.run([kernel_executable(),str(path),str(pointpath),'sample',str(WORK/'reference_for_sampling.brep')],capture_output=True,text=True,timeout=600)
    row['sample_returncode']=run.returncode;row['samples']=[]
    for line in run.stdout.splitlines():
        x,y,z,ri,ci,d=map(float,line.split());row['samples'].append(dict(point=[x,y,z],reference_inside=bool(ri),candidate_inside=bool(ci),distance=d))
    mismatches=[w for w in row['samples'] if w['reference_inside']!=w['candidate_inside']]
    row['counts']=dict(total=len(ps),returned=len(row['samples']),missing=sum(w['reference_inside'] for w in mismatches),extra=sum(w['candidate_inside'] for w in mismatches),deep_mismatches=sum(w['distance']>.05 for w in mismatches),max_distance=max([w['distance'] for w in mismatches],default=0))
    save('sample_normal_roots',r)
    row['hole_residual_volume']=sum(abs(q.Volume) for q in s.common(hole_tool(138 if side=='left' else 134)).Solids)
    row['sections']=[section_loops(s,z) for z in ([44.,44.84] if side=='left' else [46.,47.35])]
    row['passed']=row['geometry']['bop']=='passed' and run.returncode==0 and len(row['samples'])==len(ps) and not row['counts']['deep_mismatches'] and row['hole_residual_volume']<1e-6 and all(q['all_edges_accounted'] and len(q['wires'])==2 and all(w['closed'] for w in q['wires']) for q in row['sections'])
    save('sample_normal_roots',r)
r['passed']=all(s.get('passed',False) for s in r['sides']);save('sample_normal_roots',r)
