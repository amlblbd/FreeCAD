"""Test reference web surface smoothing for a normal-thickness closure."""
import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
ref=Part.Shape();ref.read(str(WORK/'reference_for_sampling.brep'))
r=[]
for ix in [194,202,153]:
    row=dict(face=ix);r.append(row);save('web_c2_trial',r)
    try:
        original=ref.Faces[ix-1];su=original.Surface.copy();row['degree']=[su.UDegree,su.VDegree]
        if ix==153:
            u0,u1,v0,v1=original.ParameterRange
            su.segment(u0,u1,0.,20.)
            row['support_trim']=[u0,u1,0.,20.]
        failures=[]
        for axis in ['U','V']:
            mult=getattr(su,'get'+axis+'Multiplicities')();deg=getattr(su,axis+'Degree')
            for k in range(len(mult)-1,1,-1):
                if mult[k-1]>deg-2:
                    if not getattr(su,'remove'+axis+'Knot')(k,deg-2,.03):failures.append([axis,k])
        row['failed_knots']=failures
        if failures:save('web_c2_trial',r);continue
        uvrows=[]
        for edge in original.OuterWire.OrderedEdges:
            points=[edge.valueAt(edge.FirstParameter+(edge.LastParameter-edge.FirstParameter)*j/64) for j in range(65)]
            if edge.Orientation=='Reversed':points.reverse()
            uvrows.append([A.Base.Vector2d(*su.parameter(p)) for p in points])
        for k in range(len(uvrows)):
            mid=(uvrows[k][-1]+uvrows[(k+1)%len(uvrows)][0])*.5;uvrows[k][-1]=mid;uvrows[(k+1)%len(uvrows)][0]=mid
        edges=[]
        for points in uvrows:
            curve=Part.Geom2d.BSplineCurve2d();curve.interpolate(points);edges.append(curve.toShape(su))
        face=Part.Face(su,Part.Wire(edges));face.fix(1e-6,1e-7,1e-4)
        u0,u1,v0,v1=face.ParameterRange
        if face.normalAt((u0+u1)/2,(v0+v1)/2).dot(original.normalAt((u0+u1)/2,(v0+v1)/2))<0:face.reverse()
        row['surface_fit_max']=max((su.value(u0+(u1-u0)*i/20,v0+(v1-v0)*j/20)-original.Surface.value(u0+(u1-u0)*i/20,v0+(v1-v0)*j/20)).Length for i in range(21) for j in range(21))
        row['face_geometry']=info(face,True);save('web_c2_trial',r)
        row['offset_doc']=face.makeOffsetShape.__doc__
        patch=face.makeOffsetShape(-2.5,.0001,False,False,0,0,True)
        row['solid']=info(patch,True);patch.exportBrep(str(WORK/('web_normal_'+str(ix)+'.brep')))
    except Exception as exc:row['error']=str(exc)
    save('web_c2_trial',r)
