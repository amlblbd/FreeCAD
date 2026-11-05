import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_rib.json').read_text());local=json.loads((W/'build_rib_local.json').read_text());old=json.loads((H/'validation_upper_return.json').read_text());connection=json.loads((W/'rib_connection.json').read_text())
assert r['passed'] and local['passed'] and old['passed'] and connection['passed']
assert sha(H/r['file'])==r['sha256'];assert sha(H/local['file'])==r['local_sha256']==local['sha256']
assert sha(H/old['file'])==r['input_sha256']==old['sha256']
shared=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','RightLowerReturn.py','UpperMount.py','UpperPost.py','UpperPad.py','UpperReturn.py']
for n in shared:assert sha(H/n)==old['source_hashes'][n]
names=shared+['TransverseRib.py','inspect_ribs.py','prepare_rib_profile.py','build_rib_local.py','check_rib_connection.py','assemble_rib.py','preview_rib.py','archive_rib.py','OpenFirstRib.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names};r['local_validation']=local;r['connection_validation']=connection
r['profile_sha256']=sha(H/'rib_profile.json');r['preview_sha256']=sha(H/'rib_comparison.png')
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['shell_sha256']=sha(H.parent/'stage4_transition/work/integrated_candidate.brep')
r['inventory']=json.loads((W/'rib_inventory.json').read_text())
r['scope']='First independent transverse rib at Z336.638786, constant 1 mm thickness and 0.35 mm whole-outline allowance. Remaining candidate ribs and other local structures pending.'
(H/'validation_rib.json').write_text(json.dumps(r,indent=2)+'\n')
print('First rib checkpoint archived; earlier assembly and shared modules preserved.')
