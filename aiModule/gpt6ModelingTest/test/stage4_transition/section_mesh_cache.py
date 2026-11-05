import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for name,z in [('left_selective_44.9_healed_0.02',44.84),('right_bridge_cropped_vertical_healed_0.001',47.35)]:
    s=Part.Shape();s.read(str(WORK/(name+'.brep')))
    row={'name':name,'variants':[]};r.append(row)
    for mode in ['plain','mesh_005','mesh_001']:
        if mode!='plain':s.tessellate(.05 if mode=='mesh_005' else .01)
        sec=s.section(Part.makePlane(600,140,A.Vector(-300,-70,z)))
        row['variants'].append(dict(mode=mode,edges=len(sec.Edges),total_length=sum(e.Length for e in sec.Edges),loops=[dict(closed=Part.Wire(es).isClosed(),length=Part.Wire(es).Length) for es in Part.sortEdges(sec.Edges)]))
        save('section_mesh_cache',r)
