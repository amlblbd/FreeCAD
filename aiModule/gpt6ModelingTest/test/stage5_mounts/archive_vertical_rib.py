import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((H/'work/assemble_vertical_rib.json').read_text());assert r['passed'];assert sha(H/r['file'])==r['sha256']
old=json.loads((H/'validation_oblique_rib.json').read_text());assert sha(H/old['file'])==r['input_sha256']==old['sha256']
for n,v in old['source_hashes'].items():assert sha(H/n)==v
names=['VerticalRib.py','check_vertical_connection.py','assemble_vertical_rib.py','OpenVerticalRib.FCMacro','archive_vertical_rib.py']
for n in names:ast.parse((H/n).read_text())
r['source_hashes']={**old['source_hashes'],**{n:sha(H/n) for n in names}}
r['local_validation']=json.loads((H/'vertical_connection_validation.json').read_text());assert r['local_validation']['passed']
assert sha(H/r['local_validation']['file'])==r['local_validation']['sha256']
r['profile_sha256']=sha(H/'vertical_rib_profile.json')
r['scope']='Vertical rib integrated with 0.35 mm whole-outline allowance; end candidates and final review pending.'
(H/'validation_vertical_rib.json').write_text(json.dumps(r,indent=2))
print('Vertical assembly archived')
