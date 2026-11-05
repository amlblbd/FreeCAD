import os,sys,json,math
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H));import TransverseRib
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'));d=A.newDocument('TopDetails');r=dict(passed=False,features=[])
for side,x,zs in [('Left',20,[588.438786,591.638786,593.438786]),('Right',197,[588.138786,591.638786,593.138786])]:
 for i,z in enumerate(zs):
  fs=[f for f in s.Faces if isinstance(f.Surface,Part.Plane) and abs(f.CenterOfMass.z-z)<.001 and abs(f.CenterOfMass.x-x)<6 and f.CenterOfMass.y<-8 and f.normalAt(0,0).z<-.999]
  assert len(fs)==1
  f=fs[0];assert len(f.Wires)==1;pts=[];edges=f.OuterWire.OrderedEdges
  for j,e in enumerate(edges):
   q=e.discretize(Number=max(2,math.ceil(e.Length/1)+1))
   if pts:
    if (q[-1]-pts[-1]).Length<(q[0]-pts[-1]).Length:q.reverse()
   elif min((q[0]-v.Point).Length for v in edges[1].Vertexes)<min((q[-1]-v.Point).Length for v in edges[1].Vertexes):q.reverse()
   pts.extend(q if not pts else q[1:])
  if (pts[-1]-pts[0]).Length<.01:pts.pop()
  o=d.addObject('PartDesign::FeaturePython',side+'TopPlate'+str(i+1));TransverseRib.Rib(o);o.DatumX=x;o.DatumZ=z;o.ConnectionAllowance=0;o.Outline=[A.Vector(p.x-x,p.y,0) for p in pts];d.recompute();o.Shape.check(True);assert o.Shape.isValid() and len(o.Shape.Solids)==1
  r['features'].append(dict(name=o.Name,z=z,volume=o.Shape.Volume))
p=H/'B_pillar_stage5_top_details_local.FCStd';d.saveAs(str(p));A.closeDocument(d.Name);d=A.openDocument(str(p));d.recompute()
for o in d.Objects:o.Shape.check(True);assert o.Shape.isValid() and len(o.Shape.Solids)==1
A.closeDocument(d.Name);r.update(passed=True,file=p.name,scope='Six separate local plates; connections and assembly pending');(H/'top_details_local_validation.json').write_text(json.dumps(r,indent=2))
