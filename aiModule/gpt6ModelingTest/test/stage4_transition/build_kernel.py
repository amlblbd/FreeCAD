"""Build the small OCCT helper using this checkout's existing MSVC toolchain."""
import hashlib,json,re,subprocess,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
WORK=HERE/'work'

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    WORK.mkdir(exist_ok=True)
    source=HERE/'kernel_heal.cpp';source_hash=sha(source)
    cache=(ROOT/'build/debug/CMakeCache.txt').read_text(encoding='utf-8')
    match=re.search(r'^CMAKE_CXX_COMPILER:FILEPATH=(.+)$',cache,re.M)
    if not match:raise RuntimeError('No configured C++ compiler in build/debug/CMakeCache.txt')
    compiler=Path(match[1].strip())
    vc=next(p for p in compiler.parents if p.name=='VC')
    setup=vc/'Auxiliary/Build/vcvars64.bat'
    library=ROOT/'.pixi/envs/default/Library'
    name='kernel_heal_'+source_hash[:12]
    target=WORK/(name+'.exe');manifest=WORK/'kernel_build.json'
    previous=json.loads(manifest.read_text()) if manifest.exists() else {}
    reused=target.exists() and previous.get('source_sha256')==source_hash and previous.get('binary_sha256')==sha(target)
    if not reused:
        command=WORK/'compile_kernel.cmd'
        command.write_text('\n'.join([
            '@echo off',f'call "{setup}" >nul','if errorlevel 1 exit /b %errorlevel%',
            f'"{compiler}" /nologo /EHsc /std:c++17 /O2 /MD /I"{library / "include/opencascade"}" "{source}" /Fo"{WORK / (name+".obj")}" /Fe"{target}" /link /LIBPATH:"{library / "lib"}" TKernel.lib TKMath.lib TKBRep.lib TKGeomBase.lib TKGeomAlgo.lib TKTopAlgo.lib TKShHealing.lib TKBO.lib TKBooL.lib',
            '']),encoding='utf-8')
        result=subprocess.run(['cmd.exe','/d','/c',str(command)],cwd=HERE,capture_output=True)
        (WORK/'kernel_compile.log').write_bytes(result.stdout+result.stderr)
        if result.returncode or not target.is_file():raise RuntimeError('Kernel helper compilation failed; see work/kernel_compile.log')
    report=dict(passed=True,source_sha256=source_hash,binary_sha256=sha(target),executable=target.name,
                compiler=str(compiler),library=str(library),reused_binary=reused)
    manifest.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print('OCCT helper ready: '+target.name)
    return 0

if __name__=='__main__':sys.exit(main())
