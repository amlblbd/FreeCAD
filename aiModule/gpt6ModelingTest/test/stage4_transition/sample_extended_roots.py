"""Dense two-way reference comparison; this is diagnostic, not full acceptance."""
import sys,os,subprocess,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
refpath=WORK/'reference_for_sampling.brep';doc.ReferenceSTEP.Shape.exportBrep(str(refpath));A.closeDocument(doc.Name)
r=[]
for side,xs,zs in [('left',[-206,-205,-204,-203,-222,-221],[42.5,43.,44.,44.7,45.]) ,
                   ('right',[204,205,206,207,208,221,222],[45.,45.5,46.,47.,47.6])]:
    path=WORK/(side+'_extended_candidate.brep')
    if not path.exists():continue
    row=dict(side=side);r.append(row);save('sample_extended_roots',r)
    s=Part.Shape();s.read(str(path));s=s.cut(hole_tool(138 if side=='left' else 134))
    row['geometry']=info(s,True);cutpath=WORK/(side+'_extended_holes.brep');s.exportBrep(str(cutpath))
    row['candidate_sha256']=hashlib.sha256(cutpath.read_bytes()).hexdigest()
    points=[(x,y,z) for x in xs for y in [-30,-20,-10,-5,-1,1,2,3,4,5] for z in zs]
    pointpath=WORK/(side+'_root_samples.txt');pointpath.write_text('\n'.join(' '.join(map(str,p)) for p in points))
    run=subprocess.run([kernel_executable(),str(cutpath),str(pointpath),'sample',str(refpath)],capture_output=True,text=True,timeout=600)
    row['sample_returncode']=run.returncode
    row['samples']=[]
    for line in run.stdout.splitlines():
        x,y,z,ri,ci,d=map(float,line.split());row['samples'].append(dict(point=[x,y,z],reference_inside=bool(ri),candidate_inside=bool(ci),distance=d))
    mismatches=[s for s in row['samples'] if s['reference_inside']!=s['candidate_inside']]
    row['counts']=dict(total=len(points),returned=len(row['samples']),missing=sum(s['reference_inside'] for s in mismatches),extra=sum(s['candidate_inside'] for s in mismatches),deep_mismatches=sum(s['distance']>.05 for s in mismatches),max_distance=max([s['distance'] for s in mismatches],default=0))
    save('sample_extended_roots',r)
