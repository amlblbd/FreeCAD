import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *

outer=read('complete_outer.brep').Faces[0].Surface
inner=read('paired_inner.brep').Faces[0].Surface
heights=[h for h in outer.getVKnots() if 40<=h<=55]
r={'bands':[]};solids=[]
for lo,hi in zip(heights,heights[1:]):
    wires=[]
    for z in [lo,hi]:
        co=outer.vIso(z);ci=inner.vIso(z)
        edges=[co.toShape(),Part.makeLine(co.value(1),ci.value(1)),ci.toShape(),Part.makeLine(ci.value(0),co.value(0))]
        w=Part.Wire(Part.__sortEdges__(edges));wires.append(w)
    try:
        solid=Part.makeLoft(wires,True,True)
        row=dict(z=[lo,hi],geometry=info(solid))
        solids.append(solid)
    except Exception as e:row=dict(z=[lo,hi],error=str(e))
    r['bands'].append(row);save('loft_trial',r)
if len(solids)==len(heights)-1:
    # Shared section faces cancel through native Boolean fusion.
    body=solids[0].multiFuse(solids[1:]);body.exportBrep(str(WORK/'loft_local.brep'))
    r['body']=info(body);save('loft_trial',r)
    cap=read('tab_solid_134.brep')
    fused=body.fuse(cap);fused.exportBrep(str(WORK/'loft_cap.brep'))
    r['with_cap']=info(fused);save('loft_trial',r)
