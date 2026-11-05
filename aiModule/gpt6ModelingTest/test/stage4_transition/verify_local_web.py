import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST))
import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
r={'sides':[],'passed':False}
for side,top,ix,xs,z in [('left',44.9,138,[-208,-212,-216,-220],44.),('right',47.5,134,[208,212,216,220],46.)]:
    body=Part.Shape();body.read(str(WORK/(side+'_candidate.brep')))
    baseline=Part.Shape();baseline.read(str(WORK/('split_'+side+'.brep')))
    row={'side':side,'web':[],'loops':[]}
    assert body.isValid() and len(body.Solids)==1 and body.isClosed()
    for height in ([43.5,44.,44.84] if side=='left' else [45.25,46.,47.35]):
        for x in xs:
            for y in [0.,2.,4.,6.]:
                p=A.Vector(x,y,height)
                if doc.ReferenceSTEP.Shape.isInside(p,1e-6,False):
                    witness=dict(point=list(p),inside=body.isInside(p,1e-6,False),strict_anchor=height==z)
                    if not witness['inside']:
                        vertex=Part.Vertex(p)
                        witness['candidate_distance']=vertex.distToShape(body)[0]
                        witness['baseline_distance']=vertex.distToShape(baseline)[0]
                        witness['baseline_inside']=baseline.isInside(p,1e-6,False)
                        witness['retained_stage3_fit']=not witness['strict_anchor'] and not witness['baseline_inside'] and witness['candidate_distance']<.05 and abs(witness['candidate_distance']-witness['baseline_distance'])<1e-5
                    row['web'].append(witness)
    for height in ([44.,44.84] if side=='left' else [46.,47.35]):
        row['loops'].append(section_loops(body,height))
    common=body.common(hole_tool(ix))
    row['hole_residual_volume']=sum(abs(s.Volume) for s in common.Solids)
    loops_ok=all(s['all_edges_accounted'] and len(s['wires'])==2 and all(w['closed'] for w in s['wires']) and abs(min(w['length'] for w in s['wires'])-30)<.001 for s in row['loops'])
    row['passed']=bool(row['web']) and all(x['inside'] or x.get('retained_stage3_fit',False) for x in row['web']) and row['hole_residual_volume']<1e-6 and loops_ok
    r['sides'].append(row);save('verify_local_web',r)
r['passed']=all(x['passed'] for x in r['sides']);save('verify_local_web',r)
A.closeDocument(doc.Name)
