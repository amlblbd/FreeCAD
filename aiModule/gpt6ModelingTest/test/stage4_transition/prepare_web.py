"""Rebuild the right transition boundary on the reference surface (C1).

This creates a conservative vertical web filler, not a normal-thickness offset.
The outer surface stays reference-derived. Stage-3 geometry is not edited.
"""
import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
original=doc.ReferenceSTEP.Shape.Faces[152];su=original.Surface.copy()
r={'reference_face':153,'sweep_direction':[0,0,-1],'sweep_length':2.5,'passed':False}
for axis in ['U','V']:
    mult=getattr(su,'get'+axis+'Multiplicities')();deg=getattr(su,axis+'Degree')
    for k in range(len(mult)-1,1,-1):
        if mult[k-1]>=deg:
            if not getattr(su,'remove'+axis+'Knot')(k,deg-1,1e-5):raise RuntimeError('C1 conversion failed')
rows=[]
for e in original.OuterWire.OrderedEdges:
    points=[e.valueAt(e.FirstParameter+(e.LastParameter-e.FirstParameter)*j/64) for j in range(65)]
    if e.Orientation=='Reversed':points.reverse()
    rows.append([A.Base.Vector2d(*su.parameter(p)) for p in points])
for k in range(len(rows)):
    mid=(rows[k][-1]+rows[(k+1)%len(rows)][0])*.5
    rows[k][-1]=mid;rows[(k+1)%len(rows)][0]=mid
edges=[]
for points in rows:
    curve=Part.Geom2d.BSplineCurve2d();curve.interpolate(points);edges.append(curve.toShape(su))
face=Part.Face(su,Part.Wire(edges));face.fix(1e-6,1e-7,1e-4)
u0,u1,v0,v1=face.ParameterRange
if face.normalAt((u0+u1)/2,(v0+v1)/2).dot(original.normalAt((u0+u1)/2,(v0+v1)/2))<0:face.reverse()
r['face']=info(face,True);save('prepare_web',r)
assert r['face']['bop']=='passed'
face.exportBrep(str(WORK/'right_web_template.brep'))
patch=face.extrude(A.Vector(0,0,-2.5));r['sweep']=info(patch,True)
patch=patch.common(Part.makeBox(14,6,2.5,A.Vector(207,-1,44.902786)))
r['cropped']=info(patch,True)
assert r['cropped']['valid'] and r['cropped']['solids']==1 and r['cropped']['bop']=='passed'
patch.exportBrep(str(WORK/'right_web_insert.brep'))
r['passed']=True;save('prepare_web',r);A.closeDocument(doc.Name)
