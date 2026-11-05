import sys,os,hashlib
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST))
import BPillarSurface
path=HERE/'B_pillar_stage4_transition.FCStd'
before=hashlib.sha256(path.read_bytes()).hexdigest()
doc=A.openDocument(str(path));doc.recompute()
r={'file':path.name,'sha256':before,'geometry':info(doc.TransitionRepairedBody.Shape,True),
   'stage3_proxy':type(doc.UpperMasterLoft.Proxy).__name__,
   'states':{name:list(doc.getObject(name).State) for name in ['TransitionRepairedBody','UpperMasterLoft','LowerCrownLoft']},'components':[]}
for ix in [134,138,159,249,166,247]:
    obj=doc.getObject('TransitionWall'+str(ix));r['components'].append(dict(name=obj.Name,geometry=info(obj.Shape,True)))
obj=doc.RightWebFiller;r['components'].append(dict(name=obj.Name,geometry=info(obj.Shape,True)))
r['file_unchanged']=hashlib.sha256(path.read_bytes()).hexdigest()==before
r['passed']=r['geometry']['valid'] and r['geometry']['solids']==1 and r['geometry']['bop']=='passed' and r['file_unchanged'] and all(x['geometry']['bop']=='passed' for x in r['components'])
save('reload_candidate',r);A.closeDocument(doc.Name)
