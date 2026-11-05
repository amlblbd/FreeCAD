import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
r=[]
for ix in [153,194,202]:
    original=doc.ReferenceSTEP.Shape.Faces[ix-1]
    for tol in [1e-5]:
        row=dict(face=ix,tolerance=tol);r.append(row)
        try:
            su=original.Surface.copy();row['before_knots']=[su.getUMultiplicities(),su.getVMultiplicities()]
            row['removed']=[]
            for axis in ['U','V']:
                mult=getattr(su,'get'+axis+'Multiplicities')();deg=getattr(su,axis+'Degree')
                for k in range(len(mult)-1,1,-1):
                    if mult[k-1]>=deg:row['removed'].append([axis,k,getattr(su,'remove'+axis+'Knot')(k,deg-1,tol)])
            edges=[]
            for e in original.OuterWire.OrderedEdges:
                curve,first,last=original.curveOnSurface(e)
                ne=curve.toShape(su,first,last)
                if e.Orientation=='Reversed':ne.reverse()
                edges.append(ne)
            f=Part.Face(su,Part.Wire(edges))
            f.fix(1e-5,1e-7,.001)
            if f.normalAt(*[sum(x)/2 for x in [f.ParameterRange[:2],f.ParameterRange[2:]]]).dot(original.normalAt(*[sum(x)/2 for x in [original.ParameterRange[:2],original.ParameterRange[2:]]]))<0:f.reverse()
            row['face_geometry']=info(f,True);save('rebuild_web_surface',r)
            p=f.extrude(A.Vector(0,0,-2.5));row['extrusion']=info(p,True)
            p.exportBrep(str(WORK/('rebuilt_web_'+str(ix)+'_'+str(tol)+'.brep')))
        except Exception as exc:row['error']=str(exc)
        save('rebuild_web_surface',r)
A.closeDocument(doc.Name)
