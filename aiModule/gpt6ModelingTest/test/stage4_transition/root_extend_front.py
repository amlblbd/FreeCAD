"""Extend the analytic main-root profile to test a seam in front of the fillet."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
r=[]
for side,ids,top,ylo in [('left',[138,247,249],45.3,-31.85751740610101),('right',[134,166,159],47.85,-31.85775091960204)]:
    row=dict(side=side,trials=[]);r.append(row);save('root_extend_front',r)
    try:
        src=Part.Shape();src.read(str(WORK/('root_'+side+'_main.brep')))
        cylinders=[f for f in src.Faces if isinstance(f.Surface,Part.Cylinder)]
        axis=max(cylinders,key=lambda f:f.Area).Surface.Axis
        if axis.y<0:axis=-axis
        plane=Part.makePlane(600,650,A.Vector(-300,0,0));plane.rotate(A.Vector(),A.Vector(1,0,0),90);plane.translate(A.Vector(0,-20,0))
        sec=src.section(plane);groups=Part.sortEdges(sec.Edges)
        if len(groups)!=1:raise RuntimeError('Expected one root profile')
        edges=[e.Curve.toShape(e.FirstParameter,e.LastParameter) for e in groups[0]]
        wire=Part.Wire(Part.__sortEdges__(edges));assert len(wire.Edges)==len(edges) and wire.isClosed()
        face=Part.Face(wire);face.translate(axis*((ylo+20)/axis.y));patch=face.extrude(axis*((5-ylo)/axis.y))
        clipx=Part.makeBox(507.7216879543039,100,20,A.Vector(-207.7216879543039,-50,35)) if side=='left' else Part.makeBox(509.95750512535005,100,20,A.Vector(-300,-50,35))
        patch=patch.common(clipx);patch.exportBrep(str(WORK/(side+'_root_extended_patch.brep')))
        clip=Part.makeBox(600,80,top-40,A.Vector(-300,-40,40));assembly=patch
        for name in ['part_'+str(i) for i in ids]+['sweep_'+side+'_ear']:
            p=Part.Shape();p.read(str(WORK/(name+'.brep')));assembly=assembly.fuse(p.common(clip))
        assembly.exportBrep(str(WORK/(side+'_root_extended_assembly.brep')))
        for seam in [4.,3.,2.5]:
            t=dict(seam=seam);row['trials'].append(t);save('root_extend_front',r)
            cutter=Part.makeBox(600,40+seam,top-40,A.Vector(-300,-40,40))
            source=Part.Shape();source.read(str(WORK/('split_'+side+'.brep')))
            body=source.cut(cutter).fuse(assembly.common(cutter));t['raw']=info(body,True);save('root_extend_front',r)
            if not body.isValid() or len(body.Solids)!=1:continue
            raw=WORK/(side+'_extended_raw.brep');out=WORK/(side+'_extended_fixed.brep');body.exportBrep(str(raw))
            run=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.001'],capture_output=True,text=True,timeout=120)
            t['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
            if run.returncode:continue
            body=Part.Shape();body.read(str(out));t['final']=info(body,True)
            if body.isValid() and body.isClosed() and len(body.Solids)==1 and t['final']['bop']=='passed':
                t['passed']=True;body.exportBrep(str(WORK/(side+'_extended_candidate.brep')));save('root_extend_front',r);break
    except Exception as exc:row['error']=str(exc)
    save('root_extend_front',r)
