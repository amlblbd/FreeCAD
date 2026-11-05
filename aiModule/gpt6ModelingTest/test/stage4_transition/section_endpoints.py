import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,names,zs in [
 ('left',['left_selective_44.9','left_selective_44.9_healed_0.02'],[44.84]),
 ('right',['right_selective_47.5','right_bridge_cropped_vertical_healed_0.001'],[47.35])]:
 for name in names:
  s=Part.Shape();s.read(str(WORK/(name+'.brep')))
  for z in zs:
   section=s.section(Part.makePlane(600,140,A.Vector(-300,-70,z)))
   row=dict(name=name,z=z,loops=[],edges=[[list(p) for p in e.discretize(Number=25)] for e in section.Edges],samples=[])
   for group in Part.sortEdges(section.Edges):
    w=Part.Wire(group);ends=[]
    for v in w.Vertexes:
     degree=sum(any(v.isSame(ve) for ve in e.Vertexes) for e in w.Edges)
     if degree==1:ends.append(dict(point=list(v.Point),tolerance=v.getTolerance(1)))
    row['loops'].append(dict(closed=w.isClosed(),length=w.Length,ends=ends))
   for x in ([-205,-206,-207] if side=='left' else [205,207,209]):
    for y in [-25,-15,0]:
     row['samples'].append(dict(point=[x,y,z],inside=s.isInside(A.Vector(x,y,z),1e-6,False)))
   r.append(row);save('section_endpoints',r)
