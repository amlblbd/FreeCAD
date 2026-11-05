import os,sys,json
from pathlib import Path
import FreeCAD as A,Part
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn
r=dict(passed=False)
def save():(W/'return_material.json').write_text(json.dumps(r,indent=2))
def clean(s):
    q=Part.Shape();q.importBrepFromString(s.exportBrepToString());return q
d=A.openDocument(str(H/'B_pillar_stage5_lower_pad.FCStd'));old=clean(d.ShellWithPad.Shape);r['source_volume']=old.Volume;A.closeDocument(d.Name);save()
d=A.openDocument(str(H/'B_pillar_stage5_right_return.FCStd'));new=clean(d.ShellWithReturn.Shape);base=clean(d.ShellWithPad.Shape);r.update(new_volume=new.Volume,embedded_base_volume=base.Volume);save()
for name,a,b in [('missing',old,new),('added',new,old),('base_missing',old,base),('base_added',base,old)]:
    diff=a.cut(b);r[name]=dict(volume=diff.Volume,solids=len(diff.Solids),valid=diff.isValid());save()
r['passed']=r['missing']['volume']<.01 and r['base_missing']['volume']<.01 and r['base_added']['volume']<.01;save()
A.closeDocument(d.Name)
