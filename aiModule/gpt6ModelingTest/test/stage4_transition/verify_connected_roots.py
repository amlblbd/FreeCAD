"""Check reference fit at root interiors on both sides of the connecting seam."""
import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'));ref=doc.ReferenceSTEP.Shape
r=dict(passed=False,sides=[])
for side,name,xs,z in [('left','left_root_measured',[-204,-205,-222],44),('right','right_root_connected',[206,207,222],46)]:
    path=WORK/(name+'.brep');row=dict(side=side,available=path.exists(),witnesses=[]);r['sides'].append(row)
    if not path.exists():continue
    s=Part.Shape();s.read(str(path));row['sha256']=hashlib.sha256(path.read_bytes()).hexdigest();row['geometry']=info(s,True)
    if len(s.Solids)!=1 or not s.isValid():continue
    for x in xs:
        for y in [-20,-10,-5,-1,1,2]:
            p=A.Vector(x,y,z);ri=ref.isInside(p,1e-6,False);si=s.isInside(p,1e-6,False)
            w=dict(point=list(p),reference_inside=ri,candidate_inside=si)
            if ri!=si:w['distance']=Part.Vertex(p).distToShape(s if ri else ref)[0]
            row['witnesses'].append(w);save('verify_connected_roots',r)
    row['hole_residual_volume']=abs(s.common(hole_tool(138 if side=='left' else 134)).Volume)
    row['section']=section_loops(s,z)
    row['passed']=all(w['reference_inside']==w['candidate_inside'] for w in row['witnesses']) and row['geometry']['bop']=='passed' and row['hole_residual_volume']<1e-6
r['passed']=all(x.get('passed',False) for x in r['sides']);save('verify_connected_roots',r)
A.closeDocument(doc.Name)
