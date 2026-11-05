import os,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
faces=[f for f in s.Faces if isinstance(f.Surface,Part.Plane) and abs(f.normalAt(0,0).z+.810475)<.001 and 110<f.CenterOfMass.z<150]
assert len(faces)==1
f=faces[0];n=-f.normalAt(0,0);origin=f.CenterOfMass;u=A.Vector(n.z,0,-n.x);v=A.Vector(0,1,0)
pts=[]
for i,e in enumerate(f.OuterWire.OrderedEdges):
 q=e.discretize(Distance=1.)
 if pts and (q[-1]-pts[-1]).Length<(q[0]-pts[-1]).Length:q.reverse()
 if not pts:
  nxt=f.OuterWire.OrderedEdges[1].Vertexes
  if min((q[0]-a.Point).Length for a in nxt)<min((q[-1]-a.Point).Length for a in nxt):q.reverse()
 pts.extend(q if not pts else q[1:])
r=dict(origin=list(origin),normal=list(n),axis_u=list(u),axis_v=list(v),outline=[[ (p-origin).dot(u),(p-origin).dot(v)] for p in pts],neighbors=[])
for g in s.Faces:
 c=g.CenterOfMass
 if -78<c.x<-60 and 110<c.z<125:
  r['neighbors'].append(dict(surface=type(g.Surface).__name__,area=g.Area,center=list(c),distance_to_oblique=f.distToShape(g)[0],vertices=[list(a.Point) for a in g.Vertexes]))
(H/'oblique_transition_survey.json').write_text(json.dumps(r,indent=2))
d=A.newDocument('ObliqueSurvey');a=d.addObject('Part::Feature','ReferenceObliqueFace');a.Shape=f
clip=Part.makeBox(50,65,40,A.Vector(-110,-35,105));b=d.addObject('Part::Feature','ReferenceTransitionContext');b.Shape=s.common(clip)
d.saveAs(str(H/'B_pillar_stage5_oblique_survey.FCStd'));A.closeDocument(d.Name)
