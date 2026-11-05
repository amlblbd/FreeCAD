"""Interpolate a C2 support for the right web and measure its fit before offsetting."""
import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
ref=Part.Shape();ref.read(str(WORK/'reference_for_sampling.brep'));original=ref.Faces[152]
r=dict(passed=False);save('right_web_interpolate',r)
try:
    u0,u1,v0,v1=original.ParameterRange;nu,nv=31,161
    us=[u0+(u1-u0)*i/(nu-1) for i in range(nu)];vs=[v0+(v1-v0)*i/(nv-1) for i in range(nv)]
    grid=[[original.Surface.value(u,v) for v in vs] for u in us]
    su=Part.BSplineSurface();r['interpolate_doc']=su.interpolate.__doc__;save('right_web_interpolate',r)
    su.approximate(Points=grid,DegMin=3,DegMax=5,Continuity=2,Tolerance=.0005,ParamType='Uniform')
    fit_points=[original.Surface.value(u0+(u1-u0)*(i+.5)/20,v0+(v1-v0)*(j+.5)/80) for i in range(20) for j in range(80)]
    r['max_fit']=max((su.value(*su.parameter(p))-p).Length for p in fit_points)
    if r['max_fit']>.005:raise RuntimeError('Interpolation fit exceeds 0.005 mm')
    rows=[]
    for e in original.OuterWire.OrderedEdges:
        ps=[e.valueAt(e.FirstParameter+(e.LastParameter-e.FirstParameter)*j/64) for j in range(65)]
        if e.Orientation=='Reversed':ps.reverse()
        rows.append([A.Base.Vector2d(*su.parameter(p)) for p in ps])
    for k in range(len(rows)):
        mid=(rows[k][-1]+rows[(k+1)%len(rows)][0])*.5;rows[k][-1]=mid;rows[(k+1)%len(rows)][0]=mid
    edges=[]
    for ps in rows:
        curve=Part.Geom2d.BSplineCurve2d();curve.interpolate(ps);edges.append(curve.toShape(su))
    face=Part.Face(su,Part.Wire(edges));face.fix(1e-6,1e-7,1e-4)
    check_u,check_v=su.parameter(original.Surface.value((u0+u1)/2,(v0+v1)/2))
    if face.normalAt(check_u,check_v).dot(original.normalAt((u0+u1)/2,(v0+v1)/2))<0:face.reverse()
    r['face']=info(face,True);save('right_web_interpolate',r)
    patch=face.makeOffsetShape(-2.5,.0001,False,False,0,0,True)
    r['solid']=info(patch,True);patch.exportBrep(str(WORK/'web_normal_153.brep'));r['passed']=r['solid']['bop']=='passed'
except Exception as exc:r['error']=str(exc)
save('right_web_interpolate',r)
