import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((H/'work/build_pad.json').read_text());assert r['passed']
assert sha(H/r['file'])==r['sha256']
assert sha(H/'B_pillar_stage5_pad_local.FCStd')==r['local_sha256']
old=json.loads((H/'validation_post.json').read_text());assert sha(H/old['file'])==r['input_sha256']==old['sha256']
for n in ['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py']:
    assert sha(H/n)==old['source_hashes'][n]
names=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','build_pad.py','preview_pad.py','archive_pad.py','OpenLowerPad.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names}
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['preview_sha256']=sha(H/'pad_mount_comparison.png')
r['scope']='Four seat bodies, forward cruciform post, and left lower front pad. Small rounds approximated by ruled faces; hidden root bridge repairs prior auxiliary-slot simplification. Other details pending.'
(H/'validation_pad.json').write_text(json.dumps(r,indent=2)+'\n')
print('Lower pad checkpoint archived; previous source modules and input preserved.')
