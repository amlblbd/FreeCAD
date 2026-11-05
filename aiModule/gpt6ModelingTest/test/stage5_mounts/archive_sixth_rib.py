import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_sixth_rib.json').read_text());local=json.loads((W/'build_sixth_rib_local.json').read_text());old=json.loads((H/'validation_fifth_rib.json').read_text());connection=json.loads((W/'sixth_rib_connection.json').read_text())
assert r['passed'] and local['passed'] and old['passed'] and connection['passed']
assert sha(H/r['file'])==r['sha256'];assert sha(H/local['file'])==r['local_sha256']==local['sha256']
assert sha(H/old['file'])==r['input_sha256']==old['sha256']
shared=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','RightLowerReturn.py','UpperMount.py','UpperPost.py','UpperPad.py','UpperReturn.py','TransverseRib.py','SecondRib.py','ThirdRib.py','FourthRib.py','FifthRib.py']
for n in shared:assert sha(H/n)==old['source_hashes'][n]
names=shared+['SixthRib.py','prepare_sixth_rib.py','build_sixth_rib_local.py','check_sixth_rib_connection.py','assemble_sixth_rib.py','preview_sixth_rib.py','archive_sixth_rib.py','OpenSixRibs.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names};r['local_validation']=local;r['connection_validation']=connection
r['profile_sha256']=sha(H/'sixth_rib_profile.json');r['preview_sha256']=sha(H/'sixth_rib_comparison.png')
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['shell_sha256']=sha(H.parent/'stage4_transition/work/integrated_candidate.brep')
r['completed_rib_datums']=[336.638786,358.638786,388.638786,442.638786,472.638786,501.638786]
r['scope']='Sixth independent transverse rib at Z501.638786; earlier ribs preserved, constant 1 mm thickness and 0.35 mm whole-outline allowance. Remaining candidate ribs and other local structures pending.'
(H/'validation_sixth_rib.json').write_text(json.dumps(r,indent=2)+'\n')
print('Sixth rib checkpoint archived; earlier assembly and shared modules preserved.')
