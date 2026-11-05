import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r={'volumes':{},'sections':[]}
for name in ['split_full_source','integrated_candidate']:
    s=Part.Shape();s.read(str(WORK/(name+'.brep')))
    vs,ts=s.tessellate(.1)
    meshvol=sum(vs[a].dot(vs[b].cross(vs[c])) for a,b,c in ts)/6
    r['volumes'][name]=dict(analytic=s.Volume,mesh_signed_volume=meshvol,deflection=.1,triangles=len(ts))
    save('inspect_geometry',r)
    if name=='integrated_candidate':
        for z in [40.,42.,44.,46.,50.,55.]:
            sec=s.section(Part.makePlane(600,140,A.Vector(-300,-70,z)))
            r['sections'].append(dict(z=z,candidate=[[list(p) for p in e.discretize(Number=max(3,min(301,int(e.Length)+2)))] for e in sec.Edges]))
            save('inspect_geometry',r)
