"""Check that topology healing retained the surface supports outside Z40..55."""
import sys,os,hashlib,collections
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *

def signature(face):
    surface=face.Surface
    if isinstance(surface,Part.BSplineSurface):
        value=[surface.UDegree,surface.VDegree,surface.getUKnots(),surface.getVKnots(),
               surface.getUMultiplicities(),surface.getVMultiplicities(),surface.getWeights(),
               [[list(p) for p in row] for row in surface.getPoles()]]
    else:value=[str(type(surface)),str(surface)]
    def rounded(value):
        if isinstance(value,float):return round(value,8)
        if isinstance(value,(list,tuple)):return [rounded(v) for v in value]
        return value
    return hashlib.sha256(json.dumps(rounded(value),sort_keys=True).encode()).hexdigest()

source=Part.Shape();source.read(str(WORK/'split_full_source.brep'))
candidate=Part.Shape();candidate.read(str(WORK/'practical_candidate.brep'))
lookup=collections.defaultdict(list)
for i,f in enumerate(candidate.Faces):lookup[signature(f)].append((i,f.Area,bbox(f)))
r={'outside_faces':[],'passed':False,'source':'split_full_source.brep','candidate':'practical_candidate.brep',
   'source_sha256':hashlib.sha256((WORK/'split_full_source.brep').read_bytes()).hexdigest(),
   'candidate_sha256':hashlib.sha256((WORK/'practical_candidate.brep').read_bytes()).hexdigest(),
   'script_sha256':hashlib.sha256((HERE/'audit_practical_preserved.py').read_bytes()).hexdigest()}
for i,f in enumerate(source.Faces):
    box=f.BoundBox
    if box.ZMax>40.+1e-6 and box.ZMin<55.-1e-6:continue
    matches=lookup.get(signature(f),[])
    error=min((abs(area-f.Area) for j,area,b in matches),default=None)
    r['outside_faces'].append(dict(source_index=i+1,surface_matches=len(matches),area_error=error,
                                   passed=error is not None and error<1e-4))
r['passed']=bool(r['outside_faces']) and all(f['passed'] for f in r['outside_faces'])
save('audit_practical_preserved',r)
