import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'practical_shell.brep'))
uses={}
for f in s.Faces:
    for e in f.Edges:
        k=e.hashCode();uses.setdefault(k,[]).append(e)
save('inspect_practical_seams',[dict(length=es[0].Length,center=list(es[0].CenterOfMass),vertices=[list(v.Point) for v in es[0].Vertexes]) for es in uses.values() if len(es)==1])
