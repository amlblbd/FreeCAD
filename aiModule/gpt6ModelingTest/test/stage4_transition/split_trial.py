import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *

o=read('complete_outer.brep').Faces[0].Surface
i=read('paired_inner.brep').Faces[0].Surface
bs=o.getVKnots();ib=i.getVKnots();a=bs.index(40.);b=bs.index(55.)
out={'u_samples':[(u,list(o.value(u,44))) for u in [0,.02,.05,.08,.1,.15,.85,.9,.92,.95,.98,1]],'parts':[]}
save('split_trial',out)
all_faces=[]
for label,ua,ub in [('left',0,.15),('core',.15,.85),('right',.85,1)]:
    fs=[]
    for k in range(a,b):
        so,si=o.copy(),i.copy();so.segment(ua,ub,bs[k],bs[k+1]);si.segment(ua,ub,ib[k],ib[k+1])
        fo,fi=so.toShape(),si.toShape();fs.extend([fo,fi]);all_faces.extend([fo,fi])
        for ix in [0,2]+([1] if k==a else [])+([3] if k==b-1 else []):
            f=Part.makeRuledSurface(fo.Edges[ix],fi.Edges[ix],1);fs.append(f)
            if (ix==0 and ua==0) or (ix==2 and ub==1) or ix in [1,3]:all_faces.append(f)
    sh=Part.makeCompound(fs);sh.sewShape();s=Part.makeSolid(sh.Shells[0])
    if s.Volume<0:s.reverse()
    s.exportBrep(str(WORK/('split_'+label+'.brep')));out['parts'].append(dict(name=label,geometry=info(s)));save('split_trial',out)
sh=Part.makeCompound(all_faces);sh.sewShape();s=Part.makeSolid(sh.Shells[0])
if s.Volume<0:s.reverse()
s.exportBrep(str(WORK/'split_whole.brep'));out['whole']=info(s);save('split_trial',out)
t=read('tab_solid_134.brep')
f=s.fuse(t);f.exportBrep(str(WORK/'split_fused.brep'));out['fused']=info(f);save('split_trial',out)
