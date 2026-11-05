"""Attribute the seam mismatches to source components or joining."""
import sys, os, subprocess
sys.path.insert(0, os.environ['BPILLAR_TRANSITION'])
from common import *
gate=json.loads((WORK/'verify_right_seam_8_boundary.json').read_text())['sides'][0]
pts=[s['point'] for s in gate['samples'] if s['reference_inside']!=s['candidate_inside']]
points=WORK/'right_seam_failed_points.txt'
points.write_text('\n'.join(' '.join(map(str,p)) for p in pts))
r={}
for name in ['right_reference_web_continuity','right_reference_corner_fixed','right_corner_strip_solid','right_corner_microedge']:
    run=subprocess.run([kernel_executable(),str(WORK/(name+'.brep')),str(points),'sample',str(WORK/'reference_for_sampling.brep')],capture_output=True,text=True,timeout=240)
    r[name]=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
    save('trace_right_corner_material',r)
