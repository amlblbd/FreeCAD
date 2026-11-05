"""Replace matching boundary faces, avoiding coincident-solid subtraction."""
import sys,os,subprocess,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
def load(name):
    s=Part.Shape();s.read(str(WORK/(name+'.brep')));return s
def key(f):
    return tuple(round(x,5) for x in [f.Area,*list(f.CenterOfMass)])
source=load('split_full_source');sourcekeys={key(f) for f in source.Faces}
remove=set();add=[];r=dict(passed=False,sides=[])
for side,name in [('left','left_corner_join_fixed'),('right','right_seam_8_fixed')]:
    old=load('split_'+side);new=load(name)
    exterior={key(f) for f in old.Faces if key(f) in sourcekeys}
    interior={key(f) for f in old.Faces if key(f) not in sourcekeys}
    remove.update(exterior)
    selected=[]
    for f in new.Faces:
        zs=[v.Point.z for v in f.Vertexes]
        cap=bool(zs) and any(max(abs(z-level) for z in zs)<1e-5 for level in [40.,55.])
        if key(f) not in interior and not cap:selected.append(f)
    add.extend(selected);r['sides'].append(dict(side=side,remove=len(exterior),internal=len(interior),insert=len(selected)))
faces=[f for f in source.Faces if key(f) not in remove]+add
raw=WORK/'practical_faces.brep';sewn=WORK/'practical_shell.brep'
Part.makeCompound(faces).exportBrep(str(raw));save('sew_practical',r)
p=subprocess.run([kernel_executable(),str(raw),str(sewn),'sewonly','.02'],capture_output=True,text=True,timeout=300)
r['sew']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('sew_practical',r)
if p.returncode:raise RuntimeError('Open or multiply connected seams')
shell=Part.Shape();shell.read(str(sewn));assert len(shell.Shells)==1
body=Part.makeSolid(shell.Shells[0])
if body.Volume<0:body.reverse()
out=WORK/'practical_candidate.brep';body.exportBrep(str(out));r['geometry']=info(body,True)
r['holes']={str(ix):sum(abs(s.Volume) for s in body.common(hole_tool(ix)).Solids) for ix in [138,134]}
r['passed']=body.isValid() and body.isClosed() and len(body.Solids)==1 and r['geometry']['bop']=='passed' and all(v<1e-6 for v in r['holes'].values())
r['candidate_sha256']=hashlib.sha256(out.read_bytes()).hexdigest();save('sew_practical',r)
