import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'right_bridge_cropped_vertical.brep'))
r={'edges':[]};pairs=[]
for i,e in enumerate(s.Edges):
    try:e.check(True)
    except Exception as exc:
        row=dict(index=i+1,error=str(exc),length=e.Length,curve=str(type(e.Curve)))
        r['edges'].append(row)
        if 'GeomAbs_C0' not in str(exc):continue
        c=e.Curve;row['degree']=c.Degree;row['multiplicities']=c.getMultiplicities();row['range']=[e.FirstParameter,e.LastParameter]
        knots=[k for k,m in zip(c.getKnots(),c.getMultiplicities()) if m>=c.Degree and e.FirstParameter+1e-9<k<e.LastParameter-1e-9]
        row['splits']=knots;save('split_c0_edges',r)
        edges=[];bounds=[e.FirstParameter]+knots+[e.LastParameter]
        for a,b in zip(bounds,bounds[1:]):edges.append(c.toShape(a,b))
        wire=Part.Wire(edges)
        if e.Orientation=='Reversed':wire.reverse()
        pairs.append((e,wire))
try:
    out=s.replaceShape(pairs);r['replaced']=info(out,True);save('split_c0_edges',r)
    out.fix(1e-6,1e-7,1e-4);r['fixed']=info(out,True)
    out.exportBrep(str(WORK/'right_split_c0.brep'))
except Exception as exc:r['error']=str(exc)
save('split_c0_edges',r)
