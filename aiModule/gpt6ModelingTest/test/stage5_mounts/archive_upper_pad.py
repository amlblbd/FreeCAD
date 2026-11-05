import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_upper_pad.json').read_text());local=json.loads((W/'build_upper_pad_local.json').read_text());old=json.loads((H/'validation_upper_post.json').read_text())
assert r['passed'] and local['passed'] and old['passed']
assert sha(H/r['file'])==r['sha256'];assert sha(H/local['file'])==r['local_sha256']==local['sha256']
assert sha(H/old['file'])==r['input_sha256']==old['sha256']
shared=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','RightLowerReturn.py','UpperMount.py','UpperPost.py']
for n in shared:assert sha(H/n)==old['source_hashes'][n]
names=shared+['UpperPad.py','build_upper_pad_local.py','assemble_upper_pad.py','preview_upper_pad.py','archive_upper_pad.py','OpenUpperPad.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names};r['local_validation']=local
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['preview_sha256']=sha(H/'upper_pad_comparison.png')
r['scope']='Upper seat lower front pad added using simplified edge transitions and root bridge. Upper right return and other local structures/ribs pending.'
(H/'validation_upper_pad.json').write_text(json.dumps(r,indent=2)+'\n')
print('Upper pad checkpoint archived; earlier assembly and shared modules preserved.')
