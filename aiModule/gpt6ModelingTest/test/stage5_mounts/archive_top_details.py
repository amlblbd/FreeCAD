import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((H/'work/assemble_top_details.json').read_text());assert r['passed'];assert sha(H/r['file'])==r['sha256']
old=json.loads((H/'validation_top_rib.json').read_text());assert sha(H/old['file'])==r['input_sha256']==old['sha256']
for n,v in old['source_hashes'].items():assert sha(H/n)==v
names=['TopDetailsUnion.py','build_top_details_local.py','check_top_details_connection.py','audit_top_details.py','assemble_top_details.py','OpenTopDetails.FCMacro','archive_top_details.py']
for n in names:ast.parse((H/n).read_text())
r['source_hashes']={**old['source_hashes'],**{n:sha(H/n) for n in names}}
r['local_validation']=json.loads((H/'top_details_connection_validation.json').read_text());assert r['local_validation']['passed']
r['audit']=json.loads((H/'top_detail_audit.json').read_text())
r['local_sha256']=sha(H/r['local_validation']['file'])
r['scope']='Six top-side plates integrated; 14 previously missing probes covered; final completeness review pending.'
(H/'validation_top_details.json').write_text(json.dumps(r,indent=2))
print('Top assembly archived')
