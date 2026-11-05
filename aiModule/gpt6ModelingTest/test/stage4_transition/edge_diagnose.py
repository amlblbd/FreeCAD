import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'left_selective_44.9.brep'))
r={'failed':[]}
for i,e in enumerate(s.Edges):
    try:e.check(True)
    except Exception as exc:
        row=dict(edge=i+1,length=e.Length,error=str(exc),faces=[])
        for j,f in enumerate(s.Faces):
            if any(e.isSame(fe) for fe in f.Edges):row['faces'].append(dict(index=j+1,area=f.Area,bbox=bbox(f),surface=str(type(f.Surface))))
        r['failed'].append(row)
save('edge_diagnose',r)
for row in r['failed']:
    for f in row['faces']:
        try:
            out=s.defeaturing([s.Faces[f['index']-1]])
            f['defeature']=info(out,True)
            out.exportBrep(str(WORK/('left_defeature_'+str(f['index'])+'.brep')))
        except Exception as exc:f['error']=str(exc)
        save('edge_diagnose',r)
