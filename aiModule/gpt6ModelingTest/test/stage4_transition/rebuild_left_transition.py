"""Reproduce and archive the verified left local checkpoint; right/full body remain pending."""
import hashlib,json,subprocess,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
WORK=HERE/'work'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
scripts=['build_kernel.py','kernel_heal.cpp','common.py','run.py','prepare_parts.py','split_trial.py','build_left_transition.py','package_left_transition.py','left_reference_probe_points.json','rebuild_left_transition.py']
inputs=[HERE.parent/'B_pillar_stage4_working.FCStd',HERE.parent/'BPillarSurface.py',HERE.parent/'stage4_work/complete_outer.brep',HERE.parent/'stage4_work/paired_inner.brep',HERE.parent/'stage4_work/tab_face_138.brep']
r=dict(passed=False,scope='Left local only; right and whole body pending',scripts={n:sha(HERE/n) for n in scripts},inputs={str(p.relative_to(HERE.parent)):sha(p) for p in inputs},steps=[])
manifest=WORK/'rebuild_left_transition.json'
def save():manifest.write_text(json.dumps(r,indent=2),encoding='utf-8')
save()
for name,result,timeout in [('build_kernel.py','kernel_build',120),('prepare_parts.py','prepare_parts',600),('split_trial.py','split_trial',600),('build_left_transition.py','verify_left_transition',1200),('package_left_transition.py','package_left_transition',600)]:
    report=WORK/(result+'.json')
    if report.exists():report.unlink()
    cmd=[sys.executable,str(HERE/name)] if name=='build_kernel.py' else [sys.executable,str(HERE/'run.py'),name,'--timeout',str(timeout)]
    p=subprocess.run(cmd,cwd=HERE,timeout=timeout+30)
    row=dict(script=name,code=p.returncode);r['steps'].append(row);save()
    if p.returncode or not report.exists():raise RuntimeError('Missing/failed result: '+name)
    data=json.loads(report.read_text())
    if result=='split_trial':
        ok=all(q['geometry']['valid'] and q['geometry']['closed'] and q['geometry']['solids']==1 for q in data['parts'])
    else:ok=data.get('passed',False)
    row['passed']=ok;row['result_sha256']=sha(report);save()
    if not ok:raise RuntimeError('Acceptance gate failed: '+name)
if any(sha(HERE/n)!=h for n,h in r['scripts'].items()):raise RuntimeError('Source changed during rebuild')
if any(sha(HERE.parent/n)!=h for n,h in r['inputs'].items()):raise RuntimeError('Input changed during rebuild')
r['passed']=True;r['output']=json.loads((WORK/'package_left_transition.json').read_text());save()
(HERE/'validation/left_transition_checkpoint.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
print('Verified left local checkpoint reproduced and archived. Right/full-body status remains pending.')
