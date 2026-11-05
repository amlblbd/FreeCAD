"""Locate remaining right join faults without changing either baseline."""
import sys, os, subprocess
sys.path.insert(0, os.environ['BPILLAR_TRANSITION'])
from common import *
results = []
for name in ['right_corner_join_fixed', 'right_join_volume']:
    p = subprocess.run([kernel_executable(), str(WORK/(name+'.brep')),
                        str(WORK/'unused.brep'), 'audit', '.02'],
                       capture_output=True, text=True, timeout=300)
    results.append(dict(name=name, code=p.returncode, stdout=p.stdout, stderr=p.stderr))
    save('audit_right_join', results)
