import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
def record(name,s):
    r.append(dict(name=name,geometry=info(s,True),material=[s.isInside(A.Vector(*p),1e-6,False) for p in [(206,-20,46),(207,-20,46),(222,-10,46)]]));save('root_join_diagnostic',r)
s=Part.Shape();s.read(str(WORK/'right_candidate.brep'));record('base',s)
for role in ['main','ear']:
    p=Part.Shape();p.read(str(WORK/('sweep_right_'+role+'.brep')))
    s=s.fuse(p);record(role,s);s.exportBrep(str(WORK/('right_after_'+role+'.brep')))
record('hole_tool',hole_tool(134))
s=s.cut(hole_tool(134));record('cut',s)
