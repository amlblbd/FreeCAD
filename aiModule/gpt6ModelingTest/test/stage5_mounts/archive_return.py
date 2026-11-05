import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((H/'work/build_return.json').read_text());fit=json.loads((H/'work/return_fit.json').read_text())
material=json.loads((H/'work/return_material.json').read_text())
mesh=json.loads((H/'work/return_mesh_volume.json').read_text())
assert r['passed'] and fit['passed'] and material['passed']
assert abs(mesh['volume_change']-(r['return']['volume']-r['contact_volume']))<1.
assert sha(H/r['file'])==r['sha256']
assert sha(H/'B_pillar_stage5_return_local.FCStd')==r['local_sha256']
old=json.loads((H/'validation_pad.json').read_text())
assert sha(H/old['file'])==r['input_sha256']==old['sha256']
assert sha(H/'B_pillar_stage5_pad_local.FCStd')==old['local_sha256']
for n in ['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py']:assert sha(H/n)==old['source_hashes'][n]
names=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','RightLowerReturn.py','inspect_right_lower.py','build_return.py','check_return_fit.py','check_return_material.py','finish_return_material.py','check_return_mesh_volume.py','preview_return.py','archive_return.py','OpenRightReturn.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names}
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['section_fit']=fit;r['material_validation']=material;r['preview_sha256']=sha(H/'right_return_sections.png')
r['mesh_volume_validation']=mesh
r['scope']='Right lower front-to-side return, approximated with five ruled profiles. Four seats, post and lower pad preserved. Other stage 5 structures pending.'
(H/'validation_return.json').write_text(json.dumps(r,indent=2)+'\n')
print('Right return checkpoint archived; input documents and shared modules unchanged.')
