import hashlib,json,re,subprocess,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3];WORK=HERE/'work'
source=HERE/(sys.argv[1] if len(sys.argv)>1 else 'right_edge_smoother.cpp')
manifest=WORK/(sys.argv[2] if len(sys.argv)>2 else 'right_smoother_build.json')
assert source.resolve().parent==HERE and manifest.resolve().parent==WORK
digest=hashlib.sha256(source.read_bytes()).hexdigest();name=source.stem+'_'+digest[:12]
cache=(ROOT/'build/debug/CMakeCache.txt').read_text(encoding='utf-8');compiler=Path(re.search(r'^CMAKE_CXX_COMPILER:FILEPATH=(.+)$',cache,re.M)[1].strip())
vc=next(p for p in compiler.parents if p.name=='VC');setup=vc/'Auxiliary/Build/vcvars64.bat';lib=ROOT/'.pixi/envs/default/Library';target=WORK/(name+'.exe')
cmd=WORK/'compile_right_smoother.cmd'
cmd.write_text('\n'.join(['@echo off',f'call "{setup}" >nul','if errorlevel 1 exit /b %errorlevel%',f'"{compiler}" /nologo /EHsc /std:c++17 /O2 /MD /I"{lib / "include/opencascade"}" "{source}" /Fo"{WORK / (name+".obj")}" /Fe"{target}" /link /LIBPATH:"{lib / "lib"}" TKernel.lib TKMath.lib TKBRep.lib TKGeomBase.lib TKGeomAlgo.lib TKTopAlgo.lib TKG3d.lib TKG2d.lib TKBO.lib TKBooL.lib TKPrim.lib','']))
p=subprocess.run(['cmd.exe','/d','/c',str(cmd)],cwd=HERE,capture_output=True);(WORK/'right_smoother_compile.log').write_bytes(p.stdout+p.stderr)
if p.returncode:raise RuntimeError('Right edge helper build failed')
manifest.write_text(json.dumps(dict(executable=target.name,source_sha256=digest,binary_sha256=hashlib.sha256(target.read_bytes()).hexdigest()),indent=2))
print(target.name)
