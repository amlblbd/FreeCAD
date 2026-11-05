import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
ref=Part.Shape();ref.read(str(WORK/'reference_for_sampling.brep'))
r=[]
for ix in [153,156,194,202]:
    f=ref.Faces[ix-1];u0,u1,v0,v1=f.ParameterRange
    r.append(dict(face=ix,surface=type(f.Surface).__name__,bbox=bbox(f),area=f.Area,normal=list(f.normalAt((u0+u1)/2,(v0+v1)/2)),edges=len(f.Edges)))
save('inspect_web_faces',r)
