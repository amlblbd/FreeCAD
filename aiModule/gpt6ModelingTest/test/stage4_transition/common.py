import json
import os
from pathlib import Path
import FreeCAD as A
import Part

HERE = Path(os.environ['BPILLAR_TRANSITION'])
TEST = HERE.parent
OLD = TEST/'stage4_work'
WORK = HERE/'work'
REAR_CUT_Y = -2.0

def kernel_executable():
    report=json.loads((WORK/'kernel_build.json').read_text())
    if not report.get('passed'):raise RuntimeError('Build the OCCT helper first')
    path=WORK/report['executable']
    if path.parent.resolve()!=WORK.resolve() or not path.is_file():raise RuntimeError('Invalid helper path')
    return str(path)

def hole_tool(ix):
    face=read('tab_face_'+str(ix)+'.brep').Faces[0]
    wires=[w for w in face.Wires if not w.isSame(face.OuterWire)]
    if len(wires)!=1:raise ValueError('Expected one rectangular hole')
    hole=Part.Face(wires[0]);hole.translate(A.Vector(0,0,.5))
    return hole.extrude(A.Vector(0,0,-3.5))

def save(name,data):
    (WORK/(name+'.json')).write_text(json.dumps(data,indent=2),encoding='utf-8')

def read(name):
    s=Part.Shape()
    s.read(str(OLD/name))
    return s

def bbox(s):
    b=s.BoundBox
    return [b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax]

def info(s,check=False):
    r=dict(valid=s.isValid(),closed=s.isClosed(),solids=len(s.Solids),faces=len(s.Faces),
           volume=s.Volume,area=s.Area,bbox=bbox(s),orientation=s.Orientation)
    if check:
        try:s.check(True);r['bop']='passed'
        except Exception as e:r['bop']=str(e)
    return r

def section_loops(shape,z,tolerance=1e-5):
    """Audit every section edge by endpoint connectivity.

    Part.Wire can silently drop section edges whose independently computed
    endpoints differ by sub-micron amounts. Never use its length as coverage.
    """
    section=shape.section(Part.makePlane(600,140,A.Vector(-300,-70,z)))
    nodes=[];degree=[];adj=[];edges=[];max_snap=0.
    for edge in section.Edges:
        if len(edge.Vertexes)!=2:raise RuntimeError('Unexpected closed or degenerate section edge')
        ids=[]
        for vertex in edge.Vertexes:
            p=vertex.Point
            matches=[((p-q).Length,i) for i,q in enumerate(nodes) if (p-q).Length<=tolerance]
            if matches:
                distance,i=min(matches);max_snap=max(max_snap,distance)
            else:i=len(nodes);nodes.append(p);degree.append(0);adj.append(set())
            ids.append(i)
        a,b=ids;degree[a]+=1;degree[b]+=1;adj[a].add(b);adj[b].add(a);edges.append((a,b,edge.Length))
    remaining=set(range(len(nodes)));loops=[]
    while remaining:
        found={remaining.pop()};todo=list(found)
        while todo:
            for j in adj[todo.pop()]-found:found.add(j);remaining.discard(j);todo.append(j)
        loops.append(dict(closed=all(degree[i]==2 for i in found),
                          edges=sum(a in found for a,b,length in edges),
                          length=sum(length for a,b,length in edges if a in found)))
    return dict(z=z,wires=loops,edge_count=len(section.Edges),max_endpoint_join=max_snap,
                endpoint_tolerance=tolerance,all_edges_accounted=sum(w['edges'] for w in loops)==len(section.Edges))

def band(lo,hi):
    so=read('complete_outer.brep').Faces[0].Surface
    si=read('paired_inner.brep').Faces[0].Surface
    bs,ib=so.getVKnots(),si.getVKnots()
    a=bs.index(lo);b=bs.index(hi) if hi is not None else len(bs)-1
    fs=[]
    for k in range(a,b):
        o,i=so.copy(),si.copy()
        o.segment(0,1,bs[k],bs[k+1]);i.segment(0,1,ib[k],ib[k+1])
        fo,fi=o.toShape(),i.toShape();fs.extend([fo,fi])
        for ix in [0,2]+([1] if k==a else [])+([3] if k==b-1 else []):
            fs.append(Part.makeRuledSurface(fo.Edges[ix],fi.Edges[ix],1))
    sewn=Part.makeCompound(fs);sewn.sewShape()
    if len(sewn.Shells)!=1:raise ValueError('Expected one shell')
    solid=Part.makeSolid(sewn.Shells[0])
    if solid.Volume<0:solid.reverse()
    return solid
