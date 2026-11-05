import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST))
import BPillarSurface

doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
ref=doc.ReferenceSTEP.Shape
result={'reference':info(ref),'tabs':{},'faces':[],'sections':[]}
for ix in [134,138,159,249]:
    f=ref.Faces[ix-1]
    result['tabs'][ix]=dict(info(f),normal=list(f.normalAt(0,0)),
        edges=[dict(length=e.Length,points=[list(v.Point) for v in e.Vertexes]) for e in f.Edges])
for ix,f in enumerate(ref.Faces,1):
    b=f.BoundBox
    if b.ZMin<60 and b.ZMax>30 and (b.XMax>185 or b.XMin<-185):
        result['faces'].append(dict(id=ix,surface=type(f.Surface).__name__,area=f.Area,bbox=bbox(f),
                                    center=list(f.CenterOfMass),normal=list(f.normalAt(*[(a+b)/2 for a,b in zip(f.ParameterRange[::2],f.ParameterRange[1::2])]))))
save('probe',result)
outer=read('complete_outer.brep');inner=read('paired_inner.brep')
for z in [38,40,42,44,46,50,55,60]:
    plane=Part.makePlane(600,140,A.Vector(-300,-70,z))
    row={'z':z}
    for key,shape in [('reference',ref),('outer',outer),('inner',inner)]:
        sec=shape.section(plane)
        row[key]=[[list(v) for v in e.discretize(Number=max(3,min(301,int(e.Length)+2)))] for e in sec.Edges]
    result['sections'].append(row);save('probe',result)
A.closeDocument(doc.Name)
