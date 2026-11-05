import json,hashlib
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_asymmetric.json').read_text());local=json.loads((W/'build_asymmetric_local.json').read_text())
assert r['passed'] and local['passed']
assert sha(H/r['file'])==r['sha256']
assert sha(H/'B_pillar_stage5_three_mounts.FCStd')==r['input_sha256']
assert sha(H/'AsymmetricMount.py')==r['module_sha256']
assert sha(H/local['file'])==local['sha256']==r['local_sha256']
assert local['outside_back_volume']<1e-6 and local['contact_volume']>0
assert all(q['expected']==q['actual'] for q in local['material'].values())
r['local_validation']=local;r['scope']='Three keyhole seats plus the asymmetric seat body; forward clip, remaining mounts and ribs are pending.'
r['source_hashes']={n:sha(H/n) for n in ['MountFeature.py','MountUnion.py','AsymmetricMount.py','inspect_asymmetric.py','build_asymmetric_local.py','assemble_asymmetric.py','preview_asymmetric.py','archive_asymmetric.py','OpenFourMounts.FCMacro']}
r['input_hashes']={n:sha(H.parent/'stage4_transition/work'/n) for n in ['reference_for_sampling.brep','integrated_candidate.brep']}
r['preview_sha256']=sha(H/'asymmetric_mount_comparison.png')
(H/'validation_asymmetric.json').write_text(json.dumps(r,indent=2)+'\n')
print('Asymmetric-seat checkpoint archived.')
