import os,sys,json
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn
r={}
for name,filename,obj in [('before','B_pillar_stage5_lower_pad.FCStd','ShellWithPad'),('after','B_pillar_stage5_right_return.FCStd','ShellWithReturn')]:
    d=A.openDocument(str(H/filename));s=d.getObject(obj).Shape
    points,triangles=s.tessellate(.1)
    volume=sum(points[i].dot(points[j].cross(points[k])) for i,j,k in triangles)/6.
    r[name]=dict(triangles=len(triangles),mesh_signed_volume=volume)
    A.closeDocument(d.Name)
r['volume_change']=r['after']['mesh_signed_volume']-r['before']['mesh_signed_volume']
(W/'return_mesh_volume.json').write_text(json.dumps(r,indent=2))
