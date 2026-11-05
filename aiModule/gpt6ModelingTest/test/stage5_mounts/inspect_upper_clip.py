import os,json,math
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work'
s=Part.Shape();s.read(str(H.parent/'stage4_transition/work/reference_for_sampling.brep'))
x,z=53.3444688915,545.65536153265;a=math.radians(47.36);cs,sn=math.cos(a),math.sin(a)
faces=[f for f in s.Faces if f.Vertexes and all(47<v.Point.x<59 and -29<v.Point.y<-8.7 and 540<v.Point.z<552 for v in f.Vertexes)]
q=Part.makeCompound(faces);q.exportBrep(str(W/'upper_clip_reference.brep'))
r=dict(lines=[[list(p) for p in e.discretize(Deflection=.03)] for e in q.Edges],sections=[])
for y in [-9.,-15.,-20.7,-24.,-28.7]:
    plane=Part.makePlane(20,20,A.Vector(116,y,61),A.Vector(0,1,0))
    # Whole reference section, then restrict by edge endpoints in the clip ROI.
    plane=Part.makePlane(100,100,A.Vector(20,0,510));plane.rotate(A.Vector(20,0,510),A.Vector(1,0,0),90);plane.translate(A.Vector(0,y,0))
    edges=[e for e in s.section(plane).Edges if e.Vertexes and all(47<v.Point.x<59 and 540<v.Point.z<552 for v in e.Vertexes)]
    r['sections'].append(dict(y=y,center_inside=s.isInside(A.Vector(x,y,z),1e-7,True),edges=[[[round(cs*(p.x-x)+sn*(p.z-z),5),round(-sn*(p.x-x)+cs*(p.z-z),5)] for p in e.discretize(Number=2)] for e in edges]))
(W/'upper_clip_reference.json').write_text(json.dumps(r,indent=2))
