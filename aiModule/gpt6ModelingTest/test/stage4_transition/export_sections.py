import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
path=WORK/'integrated_candidate.brep'
shape=Part.Shape();shape.read(str(path))
r={'candidate_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'sections':[]}
for z in [42.,44.,46.,50.]:
    section=shape.section(Part.makePlane(600,140,A.Vector(-300,-70,z)))
    r['sections'].append(dict(z=z,candidate=[[list(p) for p in e.discretize(Number=max(3,min(301,int(e.Length*3)+2)))] for e in section.Edges]))
    save('section_preview',r)
