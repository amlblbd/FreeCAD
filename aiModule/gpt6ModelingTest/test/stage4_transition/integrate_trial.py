import sys,os,time,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *

assert json.loads((WORK/'verify_local_web.json').read_text())['passed']
assert json.loads((WORK/'finalize_locals.json').read_text())['passed']

outer=read('complete_outer.brep').Faces[0].Surface
inner=read('paired_inner.brep').Faces[0].Surface
bs,ib=outer.getVKnots(),inner.getVKnots()
fs=[]
for ua,ub in [(0,.15),(.15,.85),(.85,1)]:
    for k in range(len(bs)-1):
        so,si=outer.copy(),inner.copy();so.segment(ua,ub,bs[k],bs[k+1]);si.segment(ua,ub,ib[k],ib[k+1])
        fo,fi=so.toShape(),si.toShape();fs.extend([fo,fi])
        for ix in ([0] if ua==0 else [])+([2] if ub==1 else [])+([1] if k==0 else [])+([3] if k==len(bs)-2 else []):
            fs.append(Part.makeRuledSurface(fo.Edges[ix],fi.Edges[ix],1))
sh=Part.makeCompound(fs);sh.sewShape();body=Part.makeSolid(sh.Shells[0])
if body.Volume<0:body.reverse()
body.exportBrep(str(WORK/'split_full_source.brep'))
r={'source':info(body),'steps':[]};save('integrate_trial',r)
for side,ids,top,x in [('left',[249,138,247],44.9,-300),('right',[159,134,166],47.5,180)]:
    remove=Part.makeBox(120,REAR_CUT_Y+40,top-40,A.Vector(x,-40,40))
    body=body.cut(remove)
    row={'side':side,'cut':info(body),'inserts':[]};save('integrate_trial',dict(r,current=row))
    clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
    for ix in ids:
        part=Part.Shape();part.read(str(WORK/('part_'+str(ix)+'.brep')))
        body=body.fuse(part.common(clip))
        row['inserts'].append(dict(part=ix,geometry=info(body)));save('integrate_trial',dict(r,current=row))
        if not body.Solids or not body.isValid():raise RuntimeError('Integration failed at '+str(ix))
    r['steps'].append(row);save('integrate_trial',r)
    body=body.cut(hole_tool(138 if side=='left' else 134))
patch=Part.Shape();patch.read(str(WORK/'right_web_insert.brep'))
body=body.fuse(patch).cut(hole_tool(134))
r['before_healing']=info(body);save('integrate_trial',r)
assert body.isValid() and len(body.Solids)==1
source=WORK/'integrated_unhealed.brep';body.exportBrep(str(source))
output=WORK/'integrated_candidate.brep'
run=subprocess.run([kernel_executable(),str(source),str(output),'both','.02'],capture_output=True,text=True,timeout=300)
r['kernel_healing']=dict(returncode=run.returncode,stdout=run.stdout,stderr=run.stderr);save('integrate_trial',r)
if run.returncode:raise RuntimeError('Whole-body topology repair failed')
body=Part.Shape();body.read(str(output))
r['final']=info(body,True);save('integrate_trial',r)
