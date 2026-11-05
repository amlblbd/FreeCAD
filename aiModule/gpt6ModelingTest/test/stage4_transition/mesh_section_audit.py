import sys,os,collections,math
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
import Mesh
r=[]
for side,zs in [('left',[44.,44.84]),('right',[46.,47.35])]:
    s=Part.Shape();s.read(str(WORK/(side+'_candidate.brep')))
    vs,ts=s.tessellate(.02)
    mesh=Mesh.Mesh((vs,ts));row=dict(side=side,vertices=len(vs),triangles=len(ts),mesh_solid=mesh.isSolid(),sections=[]);r.append(row);save('mesh_section_audit',r)
    for z in zs:
        segments=[]
        for tri in ts:
            points=[]
            for a,b in zip(tri,tri[1:]+tri[:1]):
                p,q=vs[a],vs[b]
                if (p.z-z)*(q.z-z)<0:
                    points.append(p+(q-p)*((z-p.z)/(q.z-p.z)))
            if len(points)==2 and (points[0]-points[1]).Length>1e-8:segments.append(points)
        result=dict(z=z,segments=len(segments),welds=[])
        for tolerance in [1e-5,.001,.02]:
            cells={};nodes=[];degree=[];adj=[]
            def node(p):
                key=tuple(int(math.floor(c/tolerance)) for c in [p.x,p.y])
                for dx in [-1,0,1]:
                    for dy in [-1,0,1]:
                        for i in cells.get((key[0]+dx,key[1]+dy),[]):
                            if (nodes[i]-p).Length<=tolerance:return i
                i=len(nodes);nodes.append(p);degree.append(0);adj.append(set());cells.setdefault(key,[]).append(i);return i
            for p,q in segments:
                a,b=node(p),node(q)
                if a==b:continue
                degree[a]+=1;degree[b]+=1;adj[a].add(b);adj[b].add(a)
            remaining={i for i in range(len(nodes)) if degree[i]};components=[]
            while remaining:
                found={remaining.pop()};todo=list(found)
                while todo:
                    for j in adj[todo.pop()]-found:found.add(j);todo.append(j);remaining.discard(j)
                components.append(dict(nodes=len(found),open_nodes=sum(degree[i]!=2 for i in found)))
            result['welds'].append(dict(tolerance=tolerance,components=components,open_points=[list(nodes[i]) for i in range(len(nodes)) if degree[i] and degree[i]!=2]))
        row['sections'].append(result);save('mesh_section_audit',r)
