"""Close planar transition gaps left by replacement boundary differences."""
import sys,os,subprocess,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
s=Part.Shape();s.read(str(WORK/'practical_shell.brep'))
uses={}
for f in s.Faces:
    for e in f.Edges:uses.setdefault(e.hashCode(),[]).append(e)
free=[es[0] for es in uses.values() if len(es)==1]
r=dict(passed=False,groups=[]);faces=list(s.Faces)
for edges in Part.sortEdges(free):
    wire=Part.Wire(edges);row=dict(edges=len(edges),closed=wire.isClosed(),length=wire.Length)
    try:
        face=Part.Face(wire)
        row.update(area=face.Area,valid=face.isValid(),surface=type(face.Surface).__name__)
        if wire.isClosed() and face.isValid():faces.append(face)
    except Exception as exc:row['error']=str(exc)
    r['groups'].append(row)
save('close_practical_seams',r)
raw=WORK/'practical_closed_faces.brep';out=WORK/'practical_closed_shell.brep'
Part.makeCompound(faces).exportBrep(str(raw))
p=subprocess.run([kernel_executable(),str(raw),str(out),'sewonly','.02'],capture_output=True,text=True,timeout=300)
r['sew']=dict(code=p.returncode,stdout=p.stdout,stderr=p.stderr);save('close_practical_seams',r)
if p.returncode:raise RuntimeError('Unclosed practical seams')
sh=Part.Shape();sh.read(str(out));assert len(sh.Shells)==1
body=Part.makeSolid(sh.Shells[0])
if body.Volume<0:body.reverse()
body.exportBrep(str(WORK/'practical_candidate.brep'));r['geometry']=info(body,True)
r['passed']=body.isValid() and body.isClosed() and len(body.Solids)==1 and r['geometry']['bop']=='passed'
save('close_practical_seams',r)
