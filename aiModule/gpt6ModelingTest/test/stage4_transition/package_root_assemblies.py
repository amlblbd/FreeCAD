"""Save inspectable local assemblies, explicitly pending body-connection acceptance."""
import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
d=A.newDocument('EarRootLocalReview');r=dict(scope='Independent local assemblies only; body connection not accepted',passed=False,sides=[])
for side,ix,points in [('left',138,[(-205,-20,44),(-204,-20,44),(-205,-10,44),(-222,-10,44)]),
                       ('right',134,[(207,-20,46),(206,-20,46),(207,-10,46),(222,-10,46)])]:
    s=Part.Shape();s.read(str(WORK/(side+'_root_assembly.brep')))
    s=s.cut(hole_tool(ix))
    row=dict(side=side,geometry=info(s,True),witnesses=[dict(point=p,inside=s.isInside(A.Vector(*p),1e-6,False)) for p in points]);r['sides'].append(row)
    row['hole_residual_volume']=abs(s.common(hole_tool(ix)).Volume)
    row['passed']=s.isValid() and len(s.Solids)==1 and row['geometry']['bop']=='passed' and all(w['inside'] for w in row['witnesses']) and row['hole_residual_volume']<1e-6
    if not row['passed']:save('package_root_assemblies',r);raise RuntimeError('Local assembly acceptance failed')
    s.exportBrep(str(WORK/(side+'_root_assembly_checked.brep')))
    o=d.addObject('PartDesign::Feature',side.title()+'RootAssembly');o.Label=side.title()+' ear root - local review only';o.Shape=s
    o.addProperty('App::PropertyString','ReviewStatus');o.ReviewStatus='Local topology and 4 material witnesses passed; front transition and full body pending'
d.recompute()
path=HERE/'B_pillar_stage4_ear_roots_local.FCStd';d.saveAs(str(path));A.closeDocument(d.Name)
d=A.openDocument(str(path));d.recompute()
r['reload']=[info(o.Shape,True) for o in d.Objects if hasattr(o,'Shape')]
r['passed']=all(x['valid'] and x['closed'] and x['solids']==1 and x['bop']=='passed' for x in r['reload'])
r['output_sha256']=hashlib.sha256(path.read_bytes()).hexdigest();save('package_root_assemblies',r)
A.closeDocument(d.Name)
