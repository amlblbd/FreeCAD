import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_tenth_rib.json').read_text());local=json.loads((W/'build_tenth_rib_local.json').read_text());old=json.loads((H/'validation_ninth_rib.json').read_text());connection=json.loads((W/'tenth_rib_connection.json').read_text())
assert r['passed'] and local['passed'] and old['passed'] and connection['passed']
assert sha(H/r['file'])==r['sha256'];assert sha(H/local['file'])==r['local_sha256']==local['sha256']
assert sha(H/old['file'])==r['input_sha256']==old['sha256']
shared=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','RightLowerReturn.py','UpperMount.py','UpperPost.py','UpperPad.py','UpperReturn.py','TransverseRib.py','SecondRib.py','ThirdRib.py','FourthRib.py','FifthRib.py','SixthRib.py','SeventhRib.py','EighthRib.py','NinthRib.py']
for n in shared:assert sha(H/n)==old['source_hashes'][n]
names=shared+['TenthRib.py','inspect_tenth_rib.py','prepare_tenth_rib.py','build_tenth_rib_local.py','check_tenth_rib_connection.py','assemble_tenth_rib.py','preview_tenth_rib.py','archive_tenth_rib.py','OpenTenRibs.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names};r['local_validation']=local;r['connection_validation']=connection
r['classification']=json.loads((W/'tenth_rib_classification.json').read_text())
r['profile_sha256']=sha(H/'tenth_rib_profile.json');r['preview_sha256']=sha(H/'tenth_rib_comparison.png')
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['shell_sha256']=sha(H.parent/'stage4_transition/work/integrated_candidate.brep')
r['completed_rib_datums']=[336.638786,358.638786,388.638786,442.638786,472.638786,501.638786,566.638786,275.878517,145.638786,116.061537]
r['scope']='Tenth independent transverse rib at Z116.061537; earlier ribs preserved, constant 1 mm thickness and 0.35 mm whole-outline allowance. Remaining candidate ribs and other local structures pending.'
(H/'validation_tenth_rib.json').write_text(json.dumps(r,indent=2)+'\n')
print('Tenth rib checkpoint archived; earlier assembly and shared modules preserved.')
