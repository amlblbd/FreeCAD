"""Reproduce the accepted ear-transition repair, including local/full/reload checks."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE=Path(__file__).resolve().parent
TEST=HERE.parent
WORK=HERE/'work'

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as stream:
        for data in iter(lambda:stream.read(1024*1024),b''):h.update(data)
    return h.hexdigest()

def accepted(task,result):
    if task=='split_trial':return len(result.get('parts',[]))==3 and result.get('whole',{}).get('valid',False)
    if task=='selective_trial':
        return all(any(x['side']==side and x['top']==top and x.get('final',{}).get('valid') and x['final']['solids']==1 for x in result) for side,top in [('left',44.9),('right',47.5)])
    if task=='integrate_trial':return result.get('final',{}).get('bop')=='passed' and result['final']['solids']==1
    if task=='package_candidate':return result.get('status')=='saved' and result.get('source_stage3_unchanged',False)
    return result.get('passed',False)

def main():
    WORK.mkdir(exist_ok=True)
    inputs=[TEST/'B_pillar_stage3.FCStd',TEST/'B_pillar_stage4_working.FCStd',TEST/'BPillarSurface.py']
    inputs += [TEST/'stage4_work'/name for name in ['complete_outer.brep','paired_inner.brep','tab_face_134.brep','tab_face_138.brep']]
    report=dict(started_utc=datetime.now(timezone.utc).isoformat(),status='running',
                inputs=[dict(path=str(p.relative_to(TEST)),sha256=sha(p)) for p in inputs],
                scripts={p.name:sha(p) for p in [*HERE.glob('*.py'),HERE/'kernel_heal.cpp']},tasks=[])
    target=WORK/'rebuild_manifest.json'
    def save():target.write_text(json.dumps(report,indent=2),encoding='utf-8')
    save()
    try:
        for task in ['kernel_build','prepare_parts','split_trial','prepare_web','selective_trial','finalize_locals','verify_local_web','integrate_trial',
                     'verify_candidate','package_candidate','reload_candidate']:
            start=time.time()
            print('Running '+task,flush=True)
            command=[sys.executable,str(HERE/'build_kernel.py')] if task=='kernel_build' else [sys.executable,str(HERE/'run.py'),task+'.py','--timeout','900']
            run=subprocess.run(command,cwd=HERE)
            path=WORK/(task+'.json')
            if run.returncode or not path.exists() or path.stat().st_mtime<start:
                raise RuntimeError(task+' did not produce a fresh result')
            result=json.loads(path.read_text(encoding='utf-8'))
            if not accepted(task,result):raise RuntimeError(task+' did not pass its acceptance gate')
            report['tasks'].append(dict(task=task,seconds=time.time()-start,result_sha256=sha(path)))
            save()
        report['inputs_unchanged']=all(sha(TEST/x['path'])==x['sha256'] for x in report['inputs'])
        if not report['inputs_unchanged']:raise RuntimeError('An input changed during the run')
        report['output_sha256']=sha(HERE/'B_pillar_stage4_transition.FCStd')
        report['status']='passed'
        save()
        print('Accepted candidate: '+str(HERE/'B_pillar_stage4_transition.FCStd'))
        return 0
    except Exception as exc:
        report['status']='failed';report['error']=str(exc);save();print(str(exc),file=sys.stderr)
        return 1

if __name__=='__main__':sys.exit(main())
