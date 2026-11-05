"""Reference material probes for the experimental root joins; no full-body acceptance."""
import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
ref=doc.ReferenceSTEP.Shape
r=dict(passed=False,sides=[])
for side in ['right','left']:
    path=WORK/(side+'_root_candidate.brep')
    row=dict(side=side,available=path.exists(),witnesses=[]);r['sides'].append(row)
    if not path.exists():continue
    s=Part.Shape();s.read(str(path));row['sha256']=hashlib.sha256(path.read_bytes()).hexdigest();row['geometry']=info(s,True)
    if len(s.Solids)!=1 or not s.isValid():continue
    points=([(207,-20,46),(206,-20,46),(207,-10,46),(222,-10,46)] if side=='right' else
            [(-205,-20,44),(-204,-20,44),(-205,-10,44),(-222,-10,44)])
    xs=[206,207,222] if side=='right' else [-204,-205,-222]
    z=46 if side=='right' else 44
    points+= [(x,y,z) for x in xs for y in [-10,-5,-1,1,2]]
    for xyz in sorted(set(points)):
        p=A.Vector(*xyz);ri=ref.isInside(p,1e-6,False);si=s.isInside(p,1e-6,False)
        w=dict(point=xyz,reference_inside=ri,candidate_inside=si)
        if ri!=si:w['distance']=Part.Vertex(p).distToShape(s if ri else ref)[0]
        row['witnesses'].append(w);save('verify_root_locals',r)
    row['passed']=all(w['reference_inside']==w['candidate_inside'] for w in row['witnesses']) and row['geometry']['bop']=='passed'
r['passed']=all(x.get('passed',False) for x in r['sides']);save('verify_root_locals',r)
A.closeDocument(doc.Name)
