"""Archive only mutually consistent fresh local/assembly checkpoints."""
import json,hashlib
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r={name:json.loads((W/(file+'.json')).read_text()) for name,file in
   [('local','build_typical'),('interface','check_interface'),('assembly','assemble_typical')]}
assert r['local']['passed'] and r['assembly']['passed']
assert r['assembly']['local_input_sha256']==r['local']['sha256']
assert r['assembly']['module_sha256']==sha(H/'MountFeature.py')
for name in ['local','assembly']:assert sha(H/r[name]['file'])==r[name]['sha256']
assert all(r['interface'][name] for name in ['hole_center_clear','slot_mouth_clear','left_front_material','right_front_material'])
assert r['interface']['intersection_volume']>0
r['scope']='Stage 5 first typical mount integrated; remaining mounting seats and ribs pending.'
r['sources']={p.name:sha(p) for p in H.glob('*.py')}
r['inputs']={name:sha(H.parent/'stage4_transition'/name) for name in ['B_pillar_stage4_engineering.FCStd','work/reference_for_sampling.brep','work/integrated_candidate.brep']}
r['artifacts']={name:sha(H/name) for name in ['B_pillar_stage5_typical_mount.step','typical_mount_comparison.png','OpenStage5.FCMacro']}
(H/'validation.json').write_text(json.dumps(r,indent=2)+'\n')
print('Stage 5 first-mount checkpoint archived.')
