import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_upper_return.json').read_text());local=json.loads((W/'build_upper_return_local.json').read_text());old=json.loads((H/'validation_upper_pad.json').read_text())
assert r['passed'] and local['passed'] and old['passed']
assert sha(H/r['file'])==r['sha256'];assert sha(H/local['file'])==r['local_sha256']==local['sha256']
assert sha(H/old['file'])==r['input_sha256']==old['sha256']
shared=['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','LowerPad.py','RightLowerReturn.py','UpperMount.py','UpperPost.py','UpperPad.py']
for n in shared:assert sha(H/n)==old['source_hashes'][n]
names=shared+['UpperReturn.py','inspect_upper_return.py','build_upper_return_local.py','check_upper_return_fit.py','assemble_upper_return.py','preview_upper_return.py','archive_upper_return.py','OpenUpperReturn.FCMacro']
for n in names:ast.parse((H/n).read_text(encoding='utf-8-sig'),filename=n)
r['source_hashes']={n:sha(H/n) for n in names};r['local_validation']=local
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['preview_sha256']=sha(H/'upper_return_sections.png')
fit=json.loads((W/'upper_return_fit.json').read_text());assert fit['passed'];r['section_fit']=fit
r['scope']='Upper seat right lower return added with measured ruled sections. Remaining local structures and independent ribs pending.'
(H/'validation_upper_return.json').write_text(json.dumps(r,indent=2)+'\n')
print('Upper return checkpoint archived; earlier assembly and shared modules preserved.')
