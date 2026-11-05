import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'))
ref=doc.ReferenceSTEP.Shape;r={'adjacent':[],'trials':[]}
cap=ref.Faces[137]
for i,f in enumerate(ref.Faces):
    shared=[e for e in f.Edges if any(e.isSame(c) for c in cap.Edges)]
    if shared:r['adjacent'].append(dict(index=i+1,surface=str(type(f.Surface)),area=f.Area,lengths=[e.Length for e in shared]))
save('native_web_probe',r)
for adj in r['adjacent']:
    if 'BSplineSurface' not in adj['surface']:continue
    ix=adj['index'];f=ref.Faces[ix-1]
    for mode in ['normal','vertical']:
        row=dict(face=ix,mode=mode);r['trials'].append(row)
        try:
            p=f.makeOffsetShape(-2.5,1e-5,fill=True) if mode=='normal' else f.extrude(A.Vector(0,0,-2.5))
            row['patch']=info(p,True);save('native_web_probe',r)
            p=p.common(Part.makeBox(600,80,4.9,A.Vector(-300,-40,40)))
            row['trim']=info(p,True);p.exportBrep(str(WORK/('left_native_web_'+mode+'.brep')));save('native_web_probe',r)
            s=Part.Shape();s.read(str(WORK/'left_selective_44.9.brep'))
            s=s.fuse(p).cut(hole_tool(138))
            row['result']=info(s,True);s.exportBrep(str(WORK/('left_web_'+mode+'.brep')))
        except Exception as exc:row['error']=str(exc)
        save('native_web_probe',r)
A.closeDocument(doc.Name)
