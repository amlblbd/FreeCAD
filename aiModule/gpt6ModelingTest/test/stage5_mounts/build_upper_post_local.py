import os,sys,json,hashlib,math
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,AsymmetricMount,ClipPost,MountUnion,UpperPost
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=dict(passed=False)
def save():(W/'build_upper_post_local.json').write_text(json.dumps(r,indent=2))
def check(s):
    try:s.check(True);bop='passed'
    except Exception as e:bop=str(e)
    return dict(valid=s.isValid(),closed=s.isClosed(),solids=len(s.Solids),faces=len(s.Faces),volume=s.Volume,bop=bop)
def good(q):return q['valid'] and q['closed'] and q['solids']==1 and q['bop']=='passed'
gate=json.loads((H/'validation_upper.json').read_text())['local_validation'];source=H/gate['file'];assert sha(source)==gate['sha256']
d=A.openDocument(str(source));seat=d.UpperAsymmetricMount;o=UpperPost.create(d,seat);d.recompute()
r['post']=check(o.Shape);save();assert good(r['post'])
reference=json.loads((W/'upper_clip_reference.json').read_text());r['section_fit']=[]
a=math.radians(o.Angle.Value);cs,sn=math.cos(a),math.sin(a);x,y,z=o.DatumX.Value,o.DatumY.Value,o.DatumZ.Value
for sec in reference['sections']:
    yy=sec['y'];plane=Part.makePlane(30,30,A.Vector(x-15,0,z-15));plane.rotate(A.Vector(x-15,0,z-15),A.Vector(1,0,0),90);plane.translate(A.Vector(0,yy,0))
    section=o.Shape.section(plane)
    pts=[(cs*(v.Point.x-x)+sn*(v.Point.z-z),-sn*(v.Point.x-x)+cs*(v.Point.z-z)) for v in section.Vertexes]
    errors=[min(math.dist(tuple(p),q) for q in pts) for edge in sec['edges'] for p in edge]
    r['section_fit'].append(dict(y=yy,vertex_count=len(pts),max_reference_vertex_distance=max(errors),center_filled=o.Shape.isInside(A.Vector(x,yy,z),1e-7,True)))
assert all(q['max_reference_vertex_distance']<.05 and q['center_filled'] for q in r['section_fit']);save()
base=o.Shape.Volume;o.Projection=22;d.recompute();r['length_trial']=check(o.Shape);r['length_volume_change']=o.Shape.Volume-base;assert good(r['length_trial']) and r['length_volume_change']>0
o.Projection=20;d.recompute()
oldx=o.Shape.CenterOfMass.x if hasattr(o.Shape,'CenterOfMass') else o.Shape.Solids[0].CenterOfMass.x
oldcross=seat.CrossX.Value;seat.CrossX=oldcross+1;d.recompute();newx=o.Shape.Solids[0].CenterOfMass.x
r['expression_follow_shift']=newx-oldx;assert abs(r['expression_follow_shift']-1)<1e-6
seat.CrossX=oldcross;d.recompute()
f=d.addObject('PartDesign::FeaturePython','UpperSeatWithPost');MountUnion.Union(f);f.Base=seat;f.Tool=o;d.recompute();r['seat_union']=check(f.Shape);save();assert good(r['seat_union'])
r['root_contact_volume']=sum(abs(s.Volume) for s in seat.Shape.common(o.Shape).Solids);assert r['root_contact_volume']>0
r['root_filled']=f.Shape.isInside(A.Vector(x,y+1.25,z),1e-7,True);assert r['root_filled']
r['keyhole_clear']=not f.Shape.isInside(A.Vector(seat.DatumX.Value,y+1.25,seat.DatumZ.Value+seat.HoleHeight.Value),1e-7,True);assert r['keyhole_clear']
ref=Part.Shape();ref.read(str(W/'upper_clip_reference.brep'));q=d.addObject('Part::Feature','PostReference');q.Shape=ref
lines=lambda s:[[list(p) for p in e.discretize(Deflection=.04)] for e in s.Edges]
(W/'upper_post_comparison.json').write_text(json.dumps(dict(reference=lines(ref),model=lines(o.Shape))))
for obj in d.Objects:
    if obj.ViewObject:obj.ViewObject.Visibility=False
if f.ViewObject:f.ViewObject.Visibility=True
target=H/'B_pillar_stage5_upper_post_local.FCStd';d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.UpperSeatWithPost.Shape);r.update(passed=good(r['reload']),file=target.name,sha256=sha(target));save();A.closeDocument(d.Name)
