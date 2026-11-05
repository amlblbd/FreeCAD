import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
ref=Part.Shape();ref.read(str(WORK/'reference_for_sampling.brep'));f=ref.Faces[152];su=f.Surface
rows=[]
for e in f.Edges:
    ps=[e.valueAt(e.FirstParameter+(e.LastParameter-e.FirstParameter)*i/64) for i in range(65)]
    uv=[su.parameter(p) for p in ps]
    rows.append(dict(urange=[min(x[0] for x in uv),max(x[0] for x in uv)],vrange=[min(x[1] for x in uv),max(x[1] for x in uv)],max_fit=max((su.value(*u)-p).Length for p,u in zip(ps,uv))))
save('inspect_right_parameters',dict(face_range=f.ParameterRange,uknots=su.getUKnots(),vknots=su.getVKnots(),edges=rows))
