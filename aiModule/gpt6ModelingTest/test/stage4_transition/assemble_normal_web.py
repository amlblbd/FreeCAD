"""Assemble walls, analytic roots and normal-thickness webs before body connection."""
import sys,os,subprocess
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
def load(name):
    s=Part.Shape();s.read(str(WORK/(name+'.brep')));return s
def root(side,role,hi):
    src=load('root_'+side+'_'+role);cyls=[f for f in src.Faces if isinstance(f.Surface,Part.Cylinder)]
    axis=max(cyls,key=lambda f:f.Area).Surface.Axis
    if axis.y<0:axis=-axis
    y=-20. if role=='main' else -10.
    lo=({'left':-31.85751740610101,'right':-31.85775091960204} if role=='main' else {'left':-12.716769,'right':-14.816769})[side]
    plane=Part.makePlane(600,650,A.Vector(-300,0,0));plane.rotate(A.Vector(),A.Vector(1,0,0),90);plane.translate(A.Vector(0,y,0))
    edges=src.section(plane).Edges;fresh=[e.Curve.toShape(e.FirstParameter,e.LastParameter) for e in edges]
    wire=Part.Wire(Part.__sortEdges__(fresh));assert wire.isClosed() and len(wire.Edges)==len(edges)
    face=Part.Face(wire);face.translate(axis*((lo-y)/axis.y));s=face.extrude(axis*((hi-lo)/axis.y))
    if role=='main':
        tool=Part.makeBox(507.7216879543039,100,20,A.Vector(-207.7216879543039,-50,35)) if side=='left' else Part.makeBox(509.95750512535005,100,20,A.Vector(-300,-50,35))
        s=s.common(tool)
    return s
r=[]
for side,ids,webids,top,ends in [('left',[138,247,249],[194,202],45.3,[3.65,3.1]),('right',[134,166,159],[153],47.85,[2.4,-1.3])]:
    row=dict(side=side,steps=[]);r.append(row);save('assemble_normal_web',r)
    if not all((WORK/('web_normal_fixed_'+str(i)+'.brep')).exists() for i in webids):row['error']='Normal web not ready';save('assemble_normal_web',r);continue
    try:
        clip=Part.makeBox(600,50,top-40,A.Vector(-300,-40,40))
        s=root(side,'main',ends[0]).common(clip)
        pieces=[('part_'+str(i),load('part_'+str(i))) for i in ids]
        pieces+=[('ear_root',root(side,'ear',ends[1]))]
        pieces+=[('web_'+str(i),load('web_normal_fixed_'+str(i))) for i in webids]
        for name,p in pieces:
            s=s.fuse(p.common(clip),.001);row['steps'].append(dict(name=name,geometry=info(s,True)));save('assemble_normal_web',r)
            if not s.isValid() or not s.Solids:raise RuntimeError('Assembly invalid at '+name)
        s=s.cut(hole_tool(ids[0]));row['assembly']=info(s,True)
        s.exportBrep(str(WORK/(side+'_normal_web_assembly.brep')))
        source=load('split_'+side);s=source.cut(clip).fuse(s)
        row['connected']=info(s,True);save('assemble_normal_web',r)
        raw=WORK/(side+'_normal_web_connected_raw.brep');out=WORK/(side+'_normal_web_connected.brep');s.exportBrep(str(raw))
        run=subprocess.run([kernel_executable(),str(raw),str(out),'measuredtolerance','.005'],capture_output=True,text=True,timeout=120)
        row['repair']=dict(code=run.returncode,stdout=run.stdout,stderr=run.stderr)
        if run.returncode:raise RuntimeError('Connection parameter repair failed')
        s=load(side+'_normal_web_connected');row['final']=info(s,True)
        row['passed']=s.isValid() and len(s.Solids)==1 and s.isClosed() and row['final']['bop']=='passed'
    except Exception as exc:row['error']=str(exc)
    save('assemble_normal_web',r)
