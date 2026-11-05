import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for name in ['root_left_main','root_fixed_left_main','sweep_left_main','root_right_main','sweep_right_main','right_root_unhealed','right_root_candidate']:
    s=Part.Shape();s.read(str(WORK/(name+'.brep')))
    pts=[(-205,-20,44),(-204,-20,44)] if 'left' in name else [(206,-20,46),(207,-20,46)]
    r.append(dict(name=name,geometry=info(s),far_inside=s.isInside(A.Vector(1000,1000,1000),1e-6,False),points=[dict(point=p,inside=s.isInside(A.Vector(*p),1e-6,False),distance=Part.Vertex(A.Vector(*p)).distToShape(s)[0]) for p in pts]))
    save('root_material_diagnostic',r)
