import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
ref=Part.Shape();ref.read(str(WORK/'reference_for_sampling.brep'))
r=[]
for i,f in enumerate(ref.Faces,1):
    if not isinstance(f.Surface,Part.Cylinder):continue
    b=f.BoundBox
    if b.ZMax<42 or b.ZMin>48 or (b.XMax<190 and b.XMin>-190):continue
    if abs(f.Surface.Axis.y)<.9:continue
    r.append(dict(face=i,bbox=bbox(f),radius=f.Surface.Radius,axis=list(f.Surface.Axis),center=list(f.Surface.Center),area=f.Area))
save('inspect_root_limits',r)
