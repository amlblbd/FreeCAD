"""Measure remaining reference fillet differences, separately from closure checks."""
import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
ref=doc.ReferenceSTEP.Shape;boundary=Part.makeCompound(ref.Faces)
candidate=Part.Shape();candidate.read(str(WORK/'integrated_candidate.brep'))
r={'candidate_sha256':hashlib.sha256((WORK/'integrated_candidate.brep').read_bytes()).hexdigest(),
   'script_sha256':hashlib.sha256((HERE/'audit_root_fillets.py').read_bytes()).hexdigest(),'witnesses':[],'passed':False}
for xyz in [(207,-20,46),(206,-20,46),(207,-10,46),(222,-10,46),
            (-205,-20,44),(-204,-20,44),(-205,-10,44),(-222,-10,44)]:
    p=A.Vector(*xyz);row=dict(point=list(p),reference_inside=ref.isInside(p,1e-6,False),candidate_inside=candidate.isInside(p,1e-6,False))
    if row['reference_inside'] and not row['candidate_inside']:
        row['reference_boundary_distance']=Part.Vertex(p).distToShape(boundary)[0]
        row['candidate_distance']=Part.Vertex(p).distToShape(candidate)[0]
    r['witnesses'].append(row);save('audit_root_fillets',r)
r['passed']=all(not x['reference_inside'] or x['candidate_inside'] for x in r['witnesses']);save('audit_root_fillets',r)
A.closeDocument(doc.Name)
