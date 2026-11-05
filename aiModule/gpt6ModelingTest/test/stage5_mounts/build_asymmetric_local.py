import os,sys,json,hashlib,math
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H));import AsymmetricMount
r=dict(passed=False)
def save():(W/'build_asymmetric_local.json').write_text(json.dumps(r,indent=2))
def check(s):
    try:s.check(True);bop='passed'
    except Exception as e:bop=str(e)
    return dict(valid=s.isValid(),closed=s.isClosed(),solids=len(s.Solids),faces=len(s.Faces),bop=bop)
def good(q):return q['valid'] and q['closed'] and q['solids']==1 and q['bop']=='passed'
body=Part.Shape();body.read(str(H.parent/'stage4_transition/work/integrated_candidate.brep'))
d=A.newDocument('AsymmetricSeat');o=d.addObject('PartDesign::FeaturePython','AsymmetricMount');AsymmetricMount.Mount(o)
x,y,z=o.DatumX.Value,o.DatumY.Value,o.DatumZ.Value
shell=d.addObject('Part::Feature','SupportShell');shell.Shape=body
o.SupportShell=shell;o.Depth=48.;o.RootOverlap=1.;o.RootSlopeX=0;o.RootSlopeZ=0
d.recompute();r['local']=check(o.Shape)
r['bbox']=[o.Shape.BoundBox.XMin,o.Shape.BoundBox.YMin,o.Shape.BoundBox.ZMin,o.Shape.BoundBox.XMax,o.Shape.BoundBox.YMax,o.Shape.BoundBox.ZMax]
o.Shape.exportBrep(str(W/'asymmetric_debug.brep'));save();assert good(r['local'])
box=Part.makeBox(49,90,39,A.Vector(105,-40,49));void=box.cut(body)
back=next(s for s in void.Solids if s.isInside(A.Vector(x,49,z+10),1e-7,True))
r['outside_back_volume']=sum(abs(q.Volume) for q in o.Shape.common(back).Solids)
save();assert r['outside_back_volume']<1e-6
checks=[('keyhole',0,9.2,False),('mouth',0,.5,False),('cross',o.CrossX.Value,o.CrossHeight.Value,False),('auxiliary',-9,2,False),('left_material',-14,10,True),('right_material',6,10,True)]
r['material']={}
for name,dx,dz,expected in checks:
    actual=o.Shape.isInside(A.Vector(x+dx,y+1.25,z+dz),1e-7,True);r['material'][name]=dict(expected=expected,actual=actual);save();assert actual==expected
vol=o.Shape.Volume;o.Wall=2.8;d.recompute();r['wall_trial']=check(o.Shape);r['volume_change']=o.Shape.Volume-vol;assert good(r['wall_trial']) and abs(r['volume_change'])>1
o.Wall=2.5;d.recompute();r['local']=check(o.Shape);assert good(r['local'])
r['parameters']={n:getattr(o,n).Value if hasattr(getattr(o,n),'Value') else getattr(o,n) for n in o.PropertiesList if o.getGroupOfProperty(n) in ['Mount parameters','Asymmetric profile'] and n!='SupportShell'}
r['contact_volume']=sum(abs(q.Volume) for q in body.common(o.Shape).Solids);assert r['contact_volume']>0
ref=Part.Shape();ref.read(str(W/'asymmetric_reference.brep'));f=d.addObject('Part::Feature','AsymmetricReference');f.Shape=ref
lines=lambda s:[[list(p) for p in e.discretize(Deflection=.08)] for e in s.Edges]
(W/'asymmetric_comparison.json').write_text(json.dumps(dict(reference=lines(ref),model=lines(o.Shape))))
o.Shape.exportBrep(str(W/'asymmetric_local.brep'))
target=H/'B_pillar_stage5_asymmetric_local.FCStd';d.recompute();d.saveAs(str(target));A.closeDocument(d.Name)
d=A.openDocument(str(target));d.recompute();r['reload']=check(d.AsymmetricMount.Shape);r['passed']=good(r['reload']);r['file']=target.name;r['sha256']=hashlib.sha256(target.read_bytes()).hexdigest();save();A.closeDocument(d.Name)
