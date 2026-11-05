"""Run a transition-repair script in the local FreeCAD runtime."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('script')
    parser.add_argument('--timeout', type=int, default=300)
    args = parser.parse_args()
    script = (HERE / args.script).resolve()
    if script.parent != HERE or not script.is_file():
        parser.error('Script must exist in stage5_mounts')
    output = HERE / 'work'
    output.mkdir(exist_ok=True)
    env = os.environ.copy()
    pixi = ROOT / '.pixi/envs/default'
    exe = ROOT / 'build/debug/bin/FreeCADCmd.exe'
    env['PATH'] = os.pathsep.join([str(exe.parent),str(pixi),str(pixi/'Library/bin'),env.get('PATH','')])
    env['BPILLAR_STAGE5'] = str(HERE)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    with (output/(script.stem+'.log')).open('wb') as log:
        try:
            result = subprocess.run([str(exe),'-u',str(output/(script.stem+'_user.cfg')),
                                     '-s',str(output/(script.stem+'_system.cfg')),str(script)],
                                    cwd=HERE,env=env,stdin=subprocess.DEVNULL,stdout=log,
                                    stderr=subprocess.STDOUT,timeout=args.timeout)
            print(script.name, 'exit', result.returncode)
            sys.exit(result.returncode)
        except subprocess.TimeoutExpired:
            print(script.name, 'TIMEOUT', args.timeout)
            sys.exit(124)
