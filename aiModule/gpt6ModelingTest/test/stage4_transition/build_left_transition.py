"""Reproduce the left local repair from reference CAD and the stage-3 split support."""
import sys,os,subprocess,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
r=dict(passed=False,steps=[]);save('verify_left_transition',r)
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'));ref=doc.ReferenceSTEP.Shape.copy();A.closeDocument(doc.Name)
refpath=WORK/'left_rebuild_reference.brep';ref.exportBrep(str(refpath))
def load(name):
    s=Part.Shape();s.read(str(WORK/(name+'.brep')));return s
def repair(s,name,mode,tol):
    raw=WORK/(name+'_raw.brep');out=WORK/(name+'.brep');s.exportBrep(str(raw))
    p=subprocess.run([kernel_executable(),str(raw),str(out),mode,str(tol)],capture_output=True,text=True,timeout=240)
    r['steps'].append(dict(name=name,mode=mode,bound=tol,code=p.returncode,stdout=p.stdout,stderr=p.stderr));save('verify_left_transition',r)
    if p.returncode:raise RuntimeError(name+' failed')
    return load(name)
def root(role):
    if role=='main':origin=(-209,-32,42.3);size=(9,33,2.92);y=-20.;lo=-31.85751740610101;hi=5.
    else:origin=(-225,-13,42.);size=(6,14,2.9);y=-10.;lo=-12.716769;hi=1.
    source=ref.common(Part.makeBox(*size,A.Vector(*origin)))
    cylinders=[f for f in source.Faces if isinstance(f.Surface,Part.Cylinder)]
    axis=max(cylinders,key=lambda f:f.Area).Surface.Axis
    if axis.y<0:axis=-axis
    plane=Part.makePlane(600,650,A.Vector(-300,0,0));plane.rotate(A.Vector(),A.Vector(1,0,0),90);plane.translate(A.Vector(0,y,0))
    groups=Part.sortEdges(source.section(plane).Edges)
    if len(groups)!=1:raise RuntimeError('Unexpected root section count')
    edges=[e.Curve.toShape(e.FirstParameter,e.LastParameter) for e in groups[0]]
    wire=Part.Wire(Part.__sortEdges__(edges))
    if not wire.isClosed() or len(wire.Edges)!=len(edges):raise RuntimeError('Incomplete root section')
    face=Part.Face(wire);face.translate(axis*((lo-y)/axis.y));solid=face.extrude(axis*((hi-lo)/axis.y))
    if role=='main':solid=solid.common(Part.makeBox(507.7216879543039,100,20,A.Vector(-207.7216879543039,-50,35)))
    solid.check(True);return solid
top=45.3
assembly=root('main');clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
for ix in [138,247,249]:assembly=assembly.fuse(load('part_'+str(ix)).common(clip))
assembly=assembly.fuse(root('ear').common(clip))
cutter=Part.makeBox(600,44,top-40,A.Vector(-300,-40,40))
body=load('split_left').cut(cutter).fuse(assembly.common(cutter))
body=repair(body,'left_rebuild_rear','measuredtolerance',.001).cut(hole_tool(138))
corner_box=Part.makeBox(35,14,15,A.Vector(-230,-4,40))
corner=repair(ref.common(corner_box),'left_rebuild_corner_c1','continuity',.005)
corner=repair(corner,'left_reference_corner_fixed','measuredtolerance',.02);corner.check(True)
body=body.cut(corner_box).fuse(corner)
body=repair(body,'left_corner_join_fixed','measuredtolerance',.02)
r['geometry']=info(body,True);save('verify_left_transition',r)
if not body.isValid() or not body.isClosed() or len(body.Solids)!=1 or r['geometry']['bop']!='passed':raise RuntimeError('Left topology gate failed')
points=json.loads((HERE/'left_reference_probe_points.json').read_text());pointfile=WORK/'left_rebuild_points.txt'
pointfile.write_text('\n'.join(' '.join(map(str,p)) for p in points))
candidate=WORK/'left_corner_join_fixed.brep'
p=subprocess.run([kernel_executable(),str(candidate),str(pointfile),'sample',str(refpath)],capture_output=True,text=True,timeout=600)
r['sample_returncode']=p.returncode;r['samples']=[]
for line in p.stdout.splitlines():
    x,y,z,ri,ci,d=map(float,line.split());r['samples'].append(dict(point=[x,y,z],reference_inside=bool(ri),candidate_inside=bool(ci),distance=d))
r['counts']=dict(total=len(points),returned=len(r['samples']),missing=sum(w['reference_inside'] and not w['candidate_inside'] for w in r['samples']),extra=sum(w['candidate_inside'] and not w['reference_inside'] for w in r['samples']))
r['holes']=sum(abs(s.Volume) for s in body.common(hole_tool(138)).Solids)
r['sections']=[section_loops(body,z) for z in [44.,44.84]]
r['candidate_sha256']=hashlib.sha256(candidate.read_bytes()).hexdigest()
r['passed']=p.returncode==0 and len(r['samples'])==len(points) and not r['counts']['missing'] and not r['counts']['extra'] and r['holes']<1e-6 and all(s['all_edges_accounted'] and len(s['wires'])==2 and all(w['closed'] for w in s['wires']) and abs(min(w['length'] for w in s['wires'])-30)<.001 for s in r['sections'])
save('verify_left_transition',r)
if not r['passed']:raise RuntimeError('Left reference fit/holes/sections failed')
