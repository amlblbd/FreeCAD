import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'));r=[]
for ix in [153,194,202]:
    row=dict(face=ix);r.append(row)
    try:
        original=doc.ReferenceSTEP.Shape.Faces[ix-1];su=original.Surface.copy()
        for axis in ['U','V']:
            mult=getattr(su,'get'+axis+'Multiplicities')();deg=getattr(su,axis+'Degree')
            for k in range(len(mult)-1,1,-1):
                if mult[k-1]>deg-2:
                    for tolerance in [1e-5,.0001,.001,.01]:
                        if getattr(su,'remove'+axis+'Knot')(k,deg-2,tolerance):
                            row.setdefault('smoothing',[]).append([axis,k,tolerance]);break
                    else:raise RuntimeError('Cannot make C2 within 0.01 mm')
        rows=[]
        for e in original.OuterWire.OrderedEdges:
            ps=[e.valueAt(e.FirstParameter+(e.LastParameter-e.FirstParameter)*j/64) for j in range(65)]
            if e.Orientation=='Reversed':ps.reverse()
            rows.append([A.Base.Vector2d(*su.parameter(p)) for p in ps])
        row['uv_gaps']=[((rows[k][-1].x-rows[(k+1)%len(rows)][0].x)**2+(rows[k][-1].y-rows[(k+1)%len(rows)][0].y)**2)**.5 for k in range(len(rows))];save('project_web_boundaries',r)
        for k in range(len(rows)):
            mid=(rows[k][-1]+rows[(k+1)%len(rows)][0])*.5
            rows[k][-1]=mid;rows[(k+1)%len(rows)][0]=mid
        edges=[]
        for points in rows:
            c=Part.Geom2d.BSplineCurve2d();c.interpolate(points)
            edges.append(c.toShape(su))
        wire=Part.Wire(edges);row['wire']=info(wire)
        f=Part.Face(su,wire);f.fix(1e-6,1e-7,1e-4)
        u0,u1,v0,v1=f.ParameterRange
        if f.normalAt((u0+u1)/2,(v0+v1)/2).dot(original.normalAt((u0+u1)/2,(v0+v1)/2))<0:f.reverse()
        row['face_geometry']=info(f,True);save('project_web_boundaries',r)
        f.exportBrep(str(WORK/('projected_face_'+str(ix)+'.brep')))
        p=f.extrude(A.Vector(0,0,-2.5));row['patch']=info(p,True)
        p.exportBrep(str(WORK/('projected_web_'+str(ix)+'.brep')))
    except Exception as exc:row['error']=str(exc)
    save('project_web_boundaries',r)
A.closeDocument(doc.Name)
