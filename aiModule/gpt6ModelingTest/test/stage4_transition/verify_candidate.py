import sys,os,math
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST))
import BPillarSurface

doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
candidate=Part.Shape();candidate.read(str(WORK/'integrated_candidate.brep'))
outer=read('complete_outer.brep').Faces[0]
inner=read('paired_inner.brep')
r={'preserved_surface_samples':[],'material_witnesses':[],'openings':[],'plate_web_witnesses':[],'sections':[],'local_witnesses':[],'passed':False}
for z in [2.,25.,38.,55.,75.,165.,310.,595.]:
    for u in [.03,.1,.25,.5,.75,.9,.97]:
        p=outer.valueAt(u,z)
        dist=Part.Vertex(p).distToShape(candidate)[0]
        pair=Part.Vertex(p).distToShape(inner)[1][0]
        midpoint=(p+pair[1])*0.5
        r['preserved_surface_samples'].append(dict(z=z,u=u,distance=dist))
        r['material_witnesses'].append(dict(z=z,u=u,point=list(midpoint),inside=candidate.isInside(midpoint,1e-6,False)))
    save('verify_candidate',r)
for ix in [134,138]:
    face=doc.ReferenceSTEP.Shape.Faces[ix-1]
    for wire in face.Wires:
        if wire.isSame(face.OuterWire):continue
        hole=Part.Face(wire);hole.translate(A.Vector(0,0,.5));tool=hole.extrude(A.Vector(0,0,-3.5))
        common=candidate.common(tool)
        r['openings'].append(dict(face=ix,residual_solids=len(common.Solids),residual_volume=sum(abs(s.Volume) for s in common.Solids)))
        save('verify_candidate',r)
r['preserved_surface_max_distance']=max(x['distance'] for x in r['preserved_surface_samples'])
r['material_witness_failures']=sum(not x['inside'] for x in r['material_witnesses'])
for ix,xs,z in [(134,[208,212,216,220],46.),(138,[-208,-212,-216,-220],44.)]:
    for x in xs:
        for y in [0.,2.,4.,6.]:
            p=A.Vector(x,y,z)
            if doc.ReferenceSTEP.Shape.isInside(p,1e-6,False):
                r['plate_web_witnesses'].append(dict(face=ix,point=list(p),inside=candidate.isInside(p,1e-6,False)))
r['plate_web_failures']=sum(not x['inside'] for x in r['plate_web_witnesses'])
local=json.loads((WORK/'verify_local_web.json').read_text())
for side in local['sides']:
    for witness in side['web']:
        p=A.Vector(*witness['point']);inside=candidate.isInside(p,1e-6,False)
        result=dict(point=witness['point'],inside=inside,passed=inside)
        if not inside and witness.get('retained_stage3_fit',False):
            result['distance']=Part.Vertex(p).distToShape(candidate)[0]
            result['retained_stage3_fit']=abs(result['distance']-witness['baseline_distance'])<1e-5
            result['passed']=result['retained_stage3_fit']
        r['local_witnesses'].append(result)
for z in [44.,44.84,46.,47.35]:r['sections'].append(section_loops(candidate,z))
sections_ok=all(x['all_edges_accounted'] and len(x['wires'])==2 and all(w['closed'] for w in x['wires']) and abs(min(w['length'] for w in x['wires'])-30)<.001 for x in r['sections'])
r['passed']=r['preserved_surface_max_distance']<1e-5 and not r['material_witness_failures'] and not r['plate_web_failures'] and all(x['residual_volume']<1e-6 for x in r['openings']) and all(x['passed'] for x in r['local_witnesses']) and sections_ok
save('verify_candidate',r)
A.closeDocument(doc.Name)
