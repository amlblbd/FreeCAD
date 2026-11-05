import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'left_selective_44.9.brep'))
r={'edges':[],'operations':[]}
for n,e in enumerate(s.Edges):
    if e.Length<.01:
        r['edges'].append(dict(index=n+1,length=e.Length,tolerance=e.getTolerance(1),vertices=[dict(point=list(v.Point),tolerance=v.getTolerance(1)) for v in e.Vertexes],faces=[i+1 for i,f in enumerate(s.Faces) if any(e.isSame(fe) for fe in f.Edges)]))
save('small_edge_probe',r)
short=[e for e in s.Edges if e.Length<.001 and len(e.Vertexes)==2]
pairs=[]
for e in short:
    a,b=e.Vertexes;mid=Part.Vertex((a.Point+b.Point)*.5);pairs.extend([(a,mid),(b,mid)])
for mode in ['shell','faces']:
    try:
        sh=s.Shells[0] if mode=='shell' else Part.makeCompound(s.Faces)
        sh=sh.removeShape(short).replaceShape(pairs)
        row={'mode':mode,'before':info(sh)};r['operations'].append(row);save('small_edge_probe',r)
        sh.fix(.001,1e-7,.002)
        row['fixed']=info(sh);save('small_edge_probe',r)
        if not sh.Shells:
            sh=Part.makeCompound(sh.Faces);sh.sewShape()
        out=Part.makeSolid(sh.Shells[0]);row['solid']=info(out,True)
        out.exportBrep(str(WORK/('left_collapsed_'+mode+'.brep')))
    except Exception as exc:r['operations'].append(dict(mode=mode,error=str(exc)))
    save('small_edge_probe',r)
