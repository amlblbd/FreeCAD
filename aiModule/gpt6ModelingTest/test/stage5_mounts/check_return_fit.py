import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn
d=A.openDocument(str(H/'B_pillar_stage5_return_local.FCStd'));m=d.SeatWithReturn.Shape
data=json.loads((W/'right_lower_sections.json').read_text());out=dict(passed=False,sections=[])
for sec in data['reference']:
    z=sec['z'];plane=Part.makePlane(12,12,A.Vector(136,-18,z));section=m.section(plane)
    curves=[e for e in sec['edges'] if len(e)>10 and min(p[1] for p in e)<-13.71 and max(p[0] for p in e)>144]
    assert len(curves)==1
    e=curves[0];pts=[e[round(i*(len(e)-1)/24)] for i in range(25)]
    errors=[Part.Vertex(A.Vector(x,y,z)).distToShape(section)[0] for x,y in pts]
    out['sections'].append(dict(z=z,samples=len(pts),max_reference_to_section_distance=max(errors),reference=e[::max(1,len(e)//100)],model=[[[p.x,p.y] for p in edge.discretize(Number=20)] for edge in section.Edges]))
out['passed']=all(s['max_reference_to_section_distance']<.35 for s in out['sections'])
(W/'return_fit.json').write_text(json.dumps(out,indent=2));assert out['passed']
A.closeDocument(d.Name)
