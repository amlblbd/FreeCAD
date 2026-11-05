import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((H/'work/assemble_top_rib.json').read_text());assert r['passed'];assert sha(H/r['file'])==r['sha256']
old=json.loads((H/'validation_vertical_rib.json').read_text());assert sha(H/old['file'])==r['input_sha256']==old['sha256']
for n,v in old['source_hashes'].items():assert sha(H/n)==v
names=['TopRib.py','prepare_top_rib.py','build_top_rib_local.py','check_top_rib_connection.py','preview_top_rib.py','inspect_top_candidate.py','assemble_top_rib.py','OpenTopRib.FCMacro','archive_top_rib.py']
for n in names:ast.parse((H/n).read_text())
r['source_hashes']={**old['source_hashes'],**{n:sha(H/n) for n in names}}
r['local_validation']=json.loads((H/'work/build_top_rib_local.json').read_text());assert r['local_validation']['passed']
assert sha(H/r['local_validation']['file'])==r['local_validation']['sha256']
r['profile_sha256']=sha(H/'top_rib_profile.json')
r['connection']=json.loads((H/'work/top_rib_connection.json').read_text());assert r['connection']['passed']
r['survey']=json.loads((H/'top_candidate_survey.json').read_text())
r['scope']='Top rib Z591.638786 integrated with constant thickness and whole-outline allowance; final completeness review pending.'
(H/'validation_top_rib.json').write_text(json.dumps(r,indent=2))
print('Top assembly archived')
