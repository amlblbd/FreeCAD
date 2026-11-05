"""Reconstruct analytic root profiles and sweep along their cylinder axes."""
import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for name,y,lo,hi in [('right_main',-20.,-31.85775091960204,1.),('right_ear',-10.,-14.816769,-2.),
                     ('left_main',-20.,-31.85751740610101,1.),('left_ear',-10.,-12.716769,1.)]:
    row={'name':name};r.append(row);save('root_profile_trial',r)
    try:
        source=Part.Shape();source.read(str(WORK/('root_'+name+'.brep')))
        cylinders=[f for f in source.Faces if isinstance(f.Surface,Part.Cylinder)]
        row['cylinders']=[dict(radius=f.Surface.Radius,axis=list(f.Surface.Axis),center=list(f.Surface.Center),area=f.Area) for f in cylinders]
        axis=max(cylinders,key=lambda f:f.Area).Surface.Axis
        if axis.y<0:axis=-axis
        plane=Part.makePlane(600,650,A.Vector(-300,0,0));plane.rotate(A.Vector(),A.Vector(1,0,0),90);plane.translate(A.Vector(0,y,0))
        section=source.section(plane)
        row['section_edges']=[dict(type=type(e.Curve).__name__,length=e.Length) for e in section.Edges]
        groups=Part.sortEdges(section.Edges);row['groups']=[]
        solids=[]
        for group in groups:
            fresh=[e.Curve.toShape(e.FirstParameter,e.LastParameter) for e in group]
            wire=Part.Wire(Part.__sortEdges__(fresh));face=Part.Face(wire)
            item=dict(edges_in=len(group),edges_out=len(wire.Edges),closed=wire.isClosed(),face=info(face,True));row['groups'].append(item)
            assert len(wire.Edges)==len(group) and wire.isClosed() and item['face']['bop']=='passed'
            face.translate(axis*((lo-y)/axis.y));solid=face.extrude(axis*((hi-lo)/axis.y))
            solids.append(solid)
        out=solids[0] if len(solids)==1 else Part.makeCompound(solids)
        if name=='right_main':out=out.common(Part.makeBox(509.95750512535005,100,20,A.Vector(-300,-50,35)))
        if name=='left_main':out=out.common(Part.makeBox(507.7216879543039,100,20,A.Vector(-207.7216879543039,-50,35)))
        row['sweep']=info(out,True);out.exportBrep(str(WORK/('sweep_'+name+'.brep')))
    except Exception as exc:row['error']=str(exc)
    save('root_profile_trial',r)
