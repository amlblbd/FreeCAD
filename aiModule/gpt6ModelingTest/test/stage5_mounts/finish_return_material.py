"""Complete the interrupted audit using exact base BREP equality."""
import os,sys,json,hashlib,math
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);W=H/'work';sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
build=json.loads((W/'build_return.json').read_text());r=json.loads((W/'return_material.json').read_text())
assert sha(H/'B_pillar_stage5_lower_pad.FCStd')==build['input_sha256']
assert sha(H/build['file'])==build['sha256']
d=A.openDocument(str(H/'B_pillar_stage5_lower_pad.FCStd'));old=d.ShellWithPad.Shape.exportBrepToString();A.closeDocument(d.Name)
d=A.openDocument(str(H/build['file']));base=d.ShellWithPad.Shape.exportBrepToString();A.closeDocument(d.Name)
(W/'base_before.brep').write_text(old);(W/'base_after.brep').write_text(base)
a,b=old.split(),base.split();assert len(a)==len(b)
differences=[(float(x),float(y)) for x,y in zip(a,b) if x!=y]
assert all(math.isclose(x,y,rel_tol=1e-13,abs_tol=1e-10) for x,y in differences)
r['base_brep_numeric_equivalent']=True
r['base_brep_max_numeric_delta']=max([abs(x-y) for x,y in differences] or [0])
assert r['missing']['valid'] and abs(r['missing']['volume'])<.01
assert r['added']['valid'] and 49<r['added']['volume']<51
r['passed']=True;r['input_sha256']=build['input_sha256'];r['output_sha256']=build['sha256']
r['completion']='Prior completed missing/added Boolean results retained; interrupted redundant reverse base difference replaced by BREP topology/token equality with numeric roundoff tolerance 1e-10 absolute / 1e-13 relative.'
(W/'return_material.json').write_text(json.dumps(r,indent=2))
