import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_upper.json').read_text());local=json.loads((W/'build_upper_local.json').read_text());old=json.loads((H/'validation_return.json').read_text())
assert r['passed'] and local['passed'] and old['passed']
assert sha(H/r['file'])==r['sha256'];assert sha(H/local['file'])==r['local_sha256']==local['sha256']
assert sha(H/old['file'])==r['input_sha256']==old['sha256']
shared=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','RightLowerReturn.py']
for n in shared:assert sha(H/n)==old['source_hashes'][n]
names=shared+['UpperMount.py','build_upper_local.py','inspect_upper_root.py','assemble_upper.py','preview_upper.py','archive_upper.py','OpenFiveMounts.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names};r['local_validation']=local
r['shell_sha256']=sha(H.parent/'stage4_transition/work/integrated_candidate.brep')
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['root_samples']=json.loads((W/'upper_root.json').read_text());r['preview_sha256']=sha(H/'upper_mount_comparison.png')
r['scope']='Five mounting seat bodies; upper asymmetric post and lower details pending. Planar upper root embedded in shell; front edge rounds simplified.'
(H/'validation_upper.json').write_text(json.dumps(r,indent=2)+'\n')
print('Five-seat checkpoint archived; earlier delivery and shared modules preserved.')
