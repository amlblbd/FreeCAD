"""Join disjoint interiors by subtracting only the common planar interfaces."""
import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
rows=[]
for side,top,x,z in [('left',45.3,-204,44),('right',47.85,206,46)]:
    row=dict(side=side);rows.append(row);save('root_sew_interface',rows)
    try:
        a=Part.Shape();a.read(str(WORK/(side+'_root_assembly_checked.brep')))
        cutter=Part.makeBox(600,38,top-40,A.Vector(-300,-40,40));a=a.common(cutter)
        s=Part.Shape();s.read(str(WORK/('split_'+side+'.brep')));s=s.cut(cutter)
        row['operands']=[info(q,True) for q in [s,a]];save('root_sew_interface',rows)
        groups=[];faces=[]
        for q in [s,a]:
            g={'y':[],'z':[]}
            for f in q.Faces:
                b=f.BoundBox
                if abs(b.YMin+2)<1e-5 and abs(b.YMax+2)<1e-5:g['y'].append(f)
                elif abs(b.ZMin-top)<1e-5 and abs(b.ZMax-top)<1e-5:g['z'].append(f)
                else:faces.append(f)
            groups.append(g)
        row['interfaces']={k:[len(g[k]) for g in groups] for k in ['y','z']}
        for key in ['y','z']:
            for i in [0,1]:
                for face in groups[i][key]:
                    result=face
                    for tool in groups[1-i][key]:result=result.cut(tool)
                    faces.extend(result.Faces)
        sh=Part.makeCompound(faces);sh.sewShape();row['shells']=len(sh.Shells)
        row['shell_info']=[dict(closed=q.isClosed(),faces=len(q.Faces)) for q in sh.Shells]
        if len(sh.Shells)!=1:raise RuntimeError('Boundary did not sew into one shell')
        s=Part.makeSolid(sh.Shells[0]);row['final']=info(s,True)
        row['root_inside']=s.isInside(A.Vector(x,-20,z),1e-6,False)
        row['far_inside']=s.isInside(A.Vector(1000,1000,1000),1e-6,False)
        s.exportBrep(str(WORK/(side+'_root_interface.brep')))
        row['passed']=s.isValid() and s.isClosed() and len(s.Solids)==1 and row['final']['bop']=='passed' and row['root_inside'] and not row['far_inside']
    except Exception as exc:row['error']=str(exc)
    save('root_sew_interface',rows)
