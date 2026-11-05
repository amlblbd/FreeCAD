import json,hashlib
from pathlib import Path
H=Path(__file__).resolve().parent;W=H/'work'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((W/'build_lower_mount.json').read_text());boundary=json.loads((W/'check_lower_boundary.json').read_text())
assert r['passed'] and boundary['passed']
assert sha(H/r['file'])==r['sha256']
assert sha(H/'B_pillar_stage5_two_mounts.FCStd')==r['input_sha256']
assert sha(H/'MountFeature.py')==r['module_sha256']
x,y,z=r['datum'];p=r['plane']
for q in boundary['samples']:
    xx,yy,zz=q['point']
    expected=y+p['depth']+p['overlap']+p['slope_x']*(xx-x)+p['slope_z']*(zz-z-8.2)
    assert abs(yy-expected)<1e-6,'Boundary samples do not match current parameters'
r['boundary']=boundary
r['scope']='Three mounting seats integrated. Other seats, independent ribs and local structures remain pending.'
r['source_hashes']={name:sha(H/name) for name in ['MountFeature.py','MountUnion.py','build_lower_mount.py','check_lower_boundary.py','preview_lower.py','archive_lower.py','OpenThreeMounts.FCMacro']}
r['input_hashes']={name:sha(H.parent/'stage4_transition/work'/name) for name in ['reference_for_sampling.brep','integrated_candidate.brep']}
r['preview_sha256']=sha(H/'lower_mount_comparison.png')
(H/'validation_lower.json').write_text(json.dumps(r,indent=2)+'\n')
print('Three-mount checkpoint archived.')
