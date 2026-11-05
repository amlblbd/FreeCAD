import os,sys,json,math
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H));import ObliqueRib
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
fs=[f for f in s.Faces if isinstance(f.Surface,Part.Plane) and abs(f.CenterOfMass.x+173.18744)<.001 and abs(abs(f.normalAt(0,0).x)-1)<1e-6]
assert len(fs)==1
f=fs[0];assert len(f.Wires)==1
pts=[]
for i,e in enumerate(f.OuterWire.OrderedEdges):
 q=e.discretize(Number=max(2,math.ceil(e.Length/2)+1))
 if pts:
  if (q[-1]-pts[-1]).Length<(q[0]-pts[-1]).Length:q.reverse()
 else:
  nxt=f.OuterWire.OrderedEdges[1].Vertexes
  if min((q[0]-a.Point).Length for a in nxt)<min((q[-1]-a.Point).Length for a in nxt):q.reverse()
 pts.extend(q if not pts else q[1:])
pairs=[g for g in s.Faces if isinstance(g.Surface,Part.Plane) and abs(g.CenterOfMass.x+172.18744)<.001 and abs(abs(g.normalAt(0,0).x)-1)<1e-6]
r=dict(passed=False,reference_area=f.Area,opposite_areas=[g.Area for g in pairs]);assert pairs
profile=dict(datum=[-173.18744,0,0],points=[[p.y,p.z,0] for p in pts]);(H/'vertical_rib_profile.json').write_text(json.dumps(profile,indent=2))
d=A.newDocument('VerticalLocal');o=d.addObject('PartDesign::FeaturePython','VerticalRib');ObliqueRib.Rib(o);o.Outline=[A.Vector(*p) for p in profile['points']]
m=A.Matrix();m.A11,m.A21,m.A31=0,1,0;m.A12,m.A22,m.A32=0,0,1;m.A13,m.A23,m.A33=1,0,0
o.Placement=A.Placement(A.Vector(*profile['datum']),A.Rotation(m));d.recompute()
def check(shape):
 shape.check(True);assert shape.isValid() and shape.isClosed() and len(shape.Solids)==1
 return dict(valid=True,closed=True,solids=1,volume=shape.Volume)
r['local']=check(o.Shape);vol=o.Shape.Volume;o.Thickness=1.2;d.recompute();check(o.Shape);assert abs(o.Shape.Volume/vol-1.2)<1e-6;o.Thickness=1;d.recompute()
shell=Part.Shape();shell.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'));r['shell_contact_volume']=shell.common(o.Shape).Volume;r['shell_distance']=shell.distToShape(o.Shape)[0]
p=H/'B_pillar_stage5_vertical_local.FCStd';d.saveAs(str(p));A.closeDocument(d.Name);d=A.openDocument(str(p));d.recompute();r['reload']=check(d.VerticalRib.Shape);A.closeDocument(d.Name)
r.update(passed=True,file=p.name,scope='Local vertical rib; assembly and connection acceptance pending');(H/'vertical_local_validation.json').write_text(json.dumps(r,indent=2))
