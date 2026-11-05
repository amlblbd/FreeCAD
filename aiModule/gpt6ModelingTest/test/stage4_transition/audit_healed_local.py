import sys,os
sys.path.insert(0,os.environ['BPILLAR_TRANSITION'])
from common import *
sys.path.insert(0,str(TEST));import BPillarSurface
doc=A.openDocument(str(TEST/'B_pillar_stage4_working.FCStd'));ref=doc.ReferenceSTEP.Shape
boundary=Part.makeCompound(ref.Faces);r={'sides':[]}
for side,name,xs,zs,hole in [
 ('left','left_selective_44.9_healed_0.02',[-220,-216,-212,-208],[43.5,44.,44.84],138),
 ('right','right_bridge_cropped_vertical_healed_0.001',[208,212,216,220],[45.25,46.,47.35],134)]:
    s=Part.Shape();s.read(str(WORK/(name+'.brep')))
    row=dict(side=side,geometry=info(s),missing=[],extra=[],reference_material_samples=0,candidate_material_samples=0,loops=[]);r['sides'].append(row)
    for z in zs:
        for x in xs:
            for y in [0.,2.,4.,6.]:
                p=A.Vector(x,y,z);ri=ref.isInside(p,1e-6,False);si=s.isInside(p,1e-6,False)
                row['reference_material_samples']+=ri;row['candidate_material_samples']+=si
                if ri!=si:
                    depth=Part.Vertex(p).distToShape(boundary)[0]
                    if depth>.05:
                        (row['missing'] if ri else row['extra']).append(dict(point=list(p),reference_boundary_distance=depth))
            save('audit_healed_local',r)
    for z in ([44.,44.84] if side=='left' else [46.,47.35]):
        row['loops'].append(dict(z=z,wires=[dict(closed=Part.Wire(es).isClosed(),length=sum(e.Length for e in es)) for es in Part.sortEdges(s.section(Part.makePlane(600,140,A.Vector(-300,-70,z))).Edges)]))
    overlap=s.common(hole_tool(hole));row['hole_residual_volume']=sum(abs(v.Volume) for v in overlap.Solids)
    save('audit_healed_local',r)
A.closeDocument(doc.Name)
