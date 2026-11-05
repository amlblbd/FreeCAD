"""Record incident geometry and tolerances at the diagnosed join faults."""
import sys, os
sys.path.insert(0, os.environ['BPILLAR_TRANSITION'])
from common import *
r = {}
for name in ['right_corner_join_fixed', 'right_reference_corner_ready', 'right_extended_holes']:
    s = Part.Shape(); s.read(str(WORK/(name+'.brep')))
    vertices = []
    for ix, v in enumerate(s.Vertexes, 1):
        p = v.Point
        if 209 < p.x < 217 and 9 < p.y < 11 and 41 < p.z < 46:
            faces = [dict(index=j, area=f.Area, surface=type(f.Surface).__name__)
                     for j, f in enumerate(s.Faces, 1) if any(v.isSame(q) for q in f.Vertexes)]
            vertices.append(dict(index=ix, xyz=[p.x,p.y,p.z], tolerance=v.getTolerance(1), faces=faces))
    r[name] = vertices
save('inspect_right_join_faults', r)
