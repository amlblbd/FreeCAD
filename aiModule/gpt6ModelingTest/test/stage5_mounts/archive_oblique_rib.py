import json,hashlib,ast
from pathlib import Path
H=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((H/'work/assemble_oblique_rib.json').read_text());assert r['passed'];assert sha(H/r['file'])==r['sha256']
old=json.loads((H/'validation_tenth_rib.json').read_text());assert sha(H/old['file'])==r['input_sha256']==old['sha256']
for n,v in old['source_hashes'].items():assert sha(H/n)==v
names=['ObliqueRib.py','ObliqueTransition.py','assemble_oblique_rib.py','OpenObliqueRib.FCMacro','archive_oblique_rib.py']
for n in names:ast.parse((H/n).read_text())
r['source_hashes']={**old['source_hashes'],**{n:sha(H/n) for n in names}}
r['scope']='Lower oblique rib and straight ruled transition integrated; vertical and end candidates pending.'
(H/'validation_oblique_rib.json').write_text(json.dumps(r,indent=2))
print('Oblique assembly archived')
