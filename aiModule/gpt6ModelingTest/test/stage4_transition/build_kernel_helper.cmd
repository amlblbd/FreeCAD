@echo off
call "D:\vs2022_community\IDE\VC\Auxiliary\Build\vcvars64.bat" >nul
if errorlevel 1 exit /b %errorlevel%
cl /nologo /EHsc /std:c++17 /O2 /MD /I"E:\FreeCAD\.pixi\envs\default\Library\include\opencascade" "%~dp0kernel_heal.cpp" /Fo"%~dp0work\kernel_heal_v2.obj" /Fe"%~dp0work\kernel_heal_v2.exe" /link /LIBPATH:"E:\FreeCAD\.pixi\envs\default\Library\lib" TKernel.lib TKMath.lib TKBRep.lib TKGeomBase.lib TKGeomAlgo.lib TKTopAlgo.lib TKShHealing.lib
