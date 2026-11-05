import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H));import MountFeature
r=json.loads((W/'build_lower_mount.json').read_text());x,y,z=r['datum'];p=r['plane']
d=A.newDocument('BoundaryCheck');o=MountFeature.create(d)
for name,value in dict(DatumX=x,DatumY=y,DatumZ=z,Depth=p['depth'],RootSlopeX=p['slope_x'],RootSlopeZ=p['slope_z'],RootOverlap=p['overlap']).items():setattr(o,name,value)
d.recompute();body=Part.Shape();body.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
def onplane(v):return abs(v.y-(y+p['depth']+p['overlap']+p['slope_x']*(v.x-x)+p['slope_z']*(v.z-z-8.2)))<1e-5
pts=set()
for e in o.Shape.Edges:
    ps=e.discretize(Number=3)
    if all(onplane(v) for v in ps):pts.update(tuple(round(t,7) for t in v) for v in ps)
out=dict(passed=False,samples=[])
for xx,yy,zz in sorted(pts):
    q=body.section(Part.makeLine(A.Vector(xx,-25,zz),A.Vector(xx,40,zz)))
    ys=sorted(v.Point.y for v in q.Vertexes)
    assert len(ys)==2
    out['samples'].append(dict(point=[xx,yy,zz],overlap=yy-ys[0],outer_clearance=ys[1]-yy))
out['min_overlap']=min(q['overlap'] for q in out['samples']);out['min_outer_clearance']=min(q['outer_clearance'] for q in out['samples'])
out['passed']=out['min_overlap']>0 and out['min_outer_clearance']>0
(W/'check_lower_boundary.json').write_text(json.dumps(out,indent=2));A.closeDocument(d.Name)
