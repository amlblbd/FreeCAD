import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,roles in [('right',[]),('left',['main','ear']),('left',['ear','main'])]:
    row=dict(side=side,roles=roles,joins=[]);r.append(row)
    try:
        s=Part.Shape();s.read(str(WORK/('right_root_unhealed.brep' if side=='right' else 'left_candidate.brep')))
        for role in roles:
            p=Part.Shape();p.read(str(WORK/('root_fixed_left_'+role+'.brep')));p.check(True)
            s=s.fuse(p);row['joins'].append(dict(role=role,geometry=info(s,True)));save('root_join_v2',r)
            if not s.isValid() or len(s.Solids)!=1:raise RuntimeError('Root union lost the local body')
        s=s.cut(hole_tool(138 if side=='left' else 134));row['before_healing']=info(s,True)
        source=WORK/(side+'_roots_raw.brep');s.exportBrep(str(source));save('root_join_v2',r)
        if row['before_healing']['bop']!='passed':
            output=WORK/(side+'_roots_healed.brep')
            run=subprocess.run([kernel_executable(),str(source),str(output),'both','.02'],capture_output=True,text=True,timeout=300)
            row['heal']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
            if run.returncode:raise RuntimeError('Root topology healing failed')
            s=Part.Shape();s.read(str(output))
        row['final']=info(s,True)
        if row['final']['bop']=='passed':s.exportBrep(str(WORK/(side+'_root_candidate.brep')))
    except Exception as exc:row['error']=str(exc)
    save('root_join_v2',r)
    if side=='left' and row.get('final',{}).get('bop')=='passed':break
