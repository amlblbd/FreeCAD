import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((H/'parameter_assembly_trials.json').read_text());f=json.loads((H/'parameter_follower_validation.json').read_text());assert r['passed'] and f['passed'];assert f['trial_sha256']==r['sha256']
assert sha(H/r['file'])==r['sha256'] and sha(H/r['source'])==r['source_sha256']
base=json.loads((H/'validation_parameter_entry.json').read_text())
for name,digest in base['source_hashes'].items():assert sha(H/name)==digest,name
names=['test_parameter_assembly.py','check_parameter_followers.py','OpenParameterTrial.FCMacro','archive_parameter_trials.py']
for name in names:ast.parse((H/name).read_text())
r['follower_validation']=f;r['source_hashes']={**base['source_hashes'],**{name:sha(H/name) for name in names}}
r['scope']='Three cumulative parameter edits only; no arbitrary parameter-range guarantee; baseline preserved'
(H/'validation_parameter_trials.json').write_text(json.dumps(r,indent=2));print('Parameter assembly trials archived')
