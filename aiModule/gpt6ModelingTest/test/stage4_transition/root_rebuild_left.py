import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for top in [45.3,45.6,46.0]:
    row=dict(top=top,steps=[]);rows.append(row)
    try:
        source=Part.Shape();source.read(str(WORK/'split_left.brep'))
        s=source.cut(Part.makeBox(600,38,top-40,A.Vector(-300,-40,40)))
        clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40))
        for name in ['part_249','part_138','part_247','sweep_left_main','root_fixed_left_ear']:
            p=Part.Shape();p.read(str(WORK/(name+'.brep')))
            s=s.fuse(p.common(clip));row['steps'].append(dict(name=name,geometry=info(s)))
            save('root_rebuild_left',rows)
            if len(s.Solids)!=1:raise RuntimeError('Union did not produce one solid')
        s=s.cut(hole_tool(138));row['raw']=info(s,True)
        src=WORK/'left_root_rebuilt_raw.brep';s.exportBrep(str(src))
        if row['raw']['bop']!='passed' or not s.isValid():
            out=WORK/'left_root_rebuilt_healed.brep'
            run=subprocess.run([kernel_executable(),str(src),str(out),'both','.02'],capture_output=True,text=True,timeout=300)
            row['heal']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
            if run.returncode:raise RuntimeError('Healing failed')
            s=Part.Shape();s.read(str(out))
        row['final']=info(s,True)
        if s.isValid() and len(s.Solids)==1 and row['final']['bop']=='passed':
            s.exportBrep(str(WORK/'left_root_candidate.brep'));row['passed']=True
            save('root_rebuild_left',rows);break
    except Exception as exc:row['error']=str(exc)
    save('root_rebuild_left',rows)
