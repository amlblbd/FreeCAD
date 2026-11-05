import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((H/'work/build_parameter_entry.json').read_text());assert r['passed'];assert sha(H/r['file'])==r['sha256']
old=json.loads((H/'validation_top_details.json').read_text());assert sha(H/old['file'])==old['sha256']==r['input_sha256']
for n,v in old['source_hashes'].items():assert sha(H/n)==v,n
names=['build_parameter_entry.py','inspect_parameter_inventory.py','OpenParameters.FCMacro','archive_parameter_entry.py']
for n in names:ast.parse((H/n).read_text())
r['source_hashes']={**old['source_hashes'],**{n:sha(H/n) for n in names}}
r['parameter_map_sha256']=sha(H/'parameter_map.json');r['scope']='Unified parameter entry and unchanged-value assembly validation; changed-value full assembly trials deferred to step 2'
(H/'validation_parameter_entry.json').write_text(json.dumps(r,indent=2));print('Unified parameter entry archived')
