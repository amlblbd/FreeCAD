import json,hashlib
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'assemble_post.json').read_text());local=json.loads((W/'build_post_local.json').read_text())
assert r['passed'] and local['passed']
assert sha(H/r['file'])==r['sha256']
assert sha(H/'B_pillar_stage5_four_mounts.FCStd')==r['input_sha256']
assert sha(H/'ClipPost.py')==r['module_sha256']
assert sha(H/local['file'])==local['sha256']==r['local_sha256']
assert local['root_contact_volume']>0 and local['root_filled'] and local['keyhole_clear']
r['local_validation']=local;r['scope']='Four seat bodies plus the forward cruciform locating post; remaining local details, other seats and independent ribs pending.'
r['source_hashes']={n:sha(H/n) for n in ['MountFeature.py','MountUnion.py','AsymmetricMount.py','ClipPost.py','inspect_clip.py','build_post_local.py','assemble_post.py','preview_post.py','archive_post.py','OpenForwardPost.FCMacro']}
r['reference_sha256']=sha(H.parent/'stage4_transition/work/reference_for_sampling.brep')
r['reference_sections']=json.loads((W/'clip_reference.json').read_text())['sections']
r['preview_sha256']=sha(H/'post_mount_comparison.png')
(H/'validation_post.json').write_text(json.dumps(r,indent=2)+'\n')
print('Forward-post checkpoint archived.')
