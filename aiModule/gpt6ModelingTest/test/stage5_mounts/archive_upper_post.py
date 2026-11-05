import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_upper_post.json').read_text());local=json.loads((W/'build_upper_post_local.json').read_text());old=json.loads((H/'validation_upper.json').read_text())
assert r['passed'] and local['passed'] and old['passed']
assert sha(H/r['file'])==r['sha256'];assert sha(H/local['file'])==r['local_sha256']==local['sha256']
assert sha(H/old['file'])==r['input_sha256']==old['sha256']
shared=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','RightLowerReturn.py','UpperMount.py']
for n in shared:assert sha(H/n)==old['source_hashes'][n]
names=shared+['UpperPost.py','inspect_upper_clip.py','build_upper_post_local.py','assemble_upper_post.py','preview_upper_post.py','archive_upper_post.py','OpenUpperPost.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names};r['local_validation']=local
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['reference_sections']=json.loads((W/'upper_clip_reference.json').read_text())['sections']
r['preview_sha256']=sha(H/'upper_post_comparison.png')
r['scope']='Five seat bodies, upper and lower forward posts; upper lower-edge details and independent ribs pending.'
(H/'validation_upper_post.json').write_text(json.dumps(r,indent=2)+'\n')
print('Upper post checkpoint archived; earlier modules and assembly preserved.')
