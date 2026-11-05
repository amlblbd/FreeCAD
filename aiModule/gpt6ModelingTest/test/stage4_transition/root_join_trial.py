import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r={'sides':[],'passed':False}
for side in ['left','right']:
    row={'side':side,'joins':[]};r['sides'].append(row)
    try:
        body=Part.Shape();body.read(str(WORK/(side+'_candidate.brep')))
        for role in ['main','ear']:
            patch=Part.Shape();patch.read(str(WORK/('sweep_'+side+'_'+role+'.brep')))
            patch.check(True)
            body=body.fuse(patch)
            row['joins'].append(dict(role=role,geometry=info(body,True)));save('root_join_trial',r)
            assert body.isValid() and len(body.Solids)==1
        body=body.cut(hole_tool(138 if side=='left' else 134))
        source=WORK/(side+'_root_unhealed.brep');body.exportBrep(str(source))
        output=WORK/(side+'_root_candidate.brep')
        check=info(body,True)
        if check['bop']=='passed':
            body.exportBrep(str(output));row['final']=check;save('root_join_trial',r);continue
        run=subprocess.run([kernel_executable(),str(source),str(output),'both','.02'],capture_output=True,text=True,timeout=300)
        row['healing']=dict(returncode=run.returncode,stdout=run.stdout,stderr=run.stderr);save('root_join_trial',r)
        assert run.returncode==0
        body=Part.Shape();body.read(str(output));row['final']=info(body,True)
    except Exception as exc:row['error']=str(exc)
    save('root_join_trial',r)
r['passed']=all(x.get('final',{}).get('bop')=='passed' and x['final']['solids']==1 for x in r['sides'])
save('root_join_trial',r)
