"""Reference fit and complete section audit for corner-completed local candidates."""
import sys,os,subprocess,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=dict(passed=False,sides=[])
grid=json.loads((WORK/'sample_extended_roots.json').read_text());web=json.loads((WORK/'verify_local_web.json').read_text())
for side in ['right']:
    row=dict(side=side);r['sides'].append(row);save('verify_right_seam_8_boundary',r)
    path=WORK/'right_seam_8_fixed.brep'
    if not path.exists():row['error']='Candidate unavailable';continue
    s=Part.Shape();s.read(str(path));row['geometry']=info(s,True)
    row['candidate_sha256']=hashlib.sha256(path.read_bytes()).hexdigest();save('verify_right_seam_8_boundary',r)
    if not s.isValid() or len(s.Solids)!=1 or row['geometry']['bop']!='passed':row['error']='Topology gate failed';continue
    pts=[(x,y,z) for x in [204.,208.,212.,216.,220.] for y in [7.8,8.,8.2,9.,10.] for z in [41.,42.,42.6,43.,44.,44.8,45.,46.,47.,48.,50.,54.]]
    pts=sorted(set(pts));points=WORK/(side+'_seam_boundary_samples.txt');points.write_text('\n'.join(' '.join(map(str,p)) for p in pts))
    run=subprocess.run([kernel_executable(),str(path),str(points),'sample',str(WORK/'reference_for_sampling.brep')],capture_output=True,text=True,timeout=600)
    row['samples']=[];row['sample_returncode']=run.returncode
    for line in run.stdout.splitlines():
        x,y,z,ri,ci,d=map(float,line.split());row['samples'].append(dict(point=[x,y,z],reference_inside=bool(ri),candidate_inside=bool(ci),distance=d))
    mismatch=[w for w in row['samples'] if w['reference_inside']!=w['candidate_inside']]
    row['counts']=dict(total=len(pts),returned=len(row['samples']),missing=sum(w['reference_inside'] for w in mismatch),extra=sum(w['candidate_inside'] for w in mismatch),deep_mismatches=sum(w['distance']>.05 for w in mismatch),max_distance=max([w['distance'] for w in mismatch],default=0))
    save('verify_right_seam_8_boundary',r)
    row['holes']=sum(abs(q.Volume) for q in s.common(hole_tool(138 if side=='left' else 134)).Solids)
    row['sections']=[section_loops(s,z) for z in ([44.,44.84] if side=='left' else [46.,47.35])]
    row['passed']=run.returncode==0 and len(row['samples'])==len(pts) and not row['counts']['missing'] and not row['counts']['extra'] and row['holes']<1e-6 and all(q['all_edges_accounted'] and len(q['wires'])==2 and all(w['closed'] for w in q['wires']) for q in row['sections'])
    save('verify_right_seam_8_boundary',r)
r['passed']=all(s.get('passed',False) for s in r['sides']);save('verify_right_seam_8_boundary',r)
