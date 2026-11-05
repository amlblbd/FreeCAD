"""Top transverse rib with its own measured profile and stable name."""
import FreeCAD as A
import TransverseRib
def create(d,profile):
    o=d.addObject('PartDesign::FeaturePython','TopTransverseRib');TransverseRib.Rib(o)
    o.DatumX,o.DatumY,o.DatumZ=profile['datum'];o.Outline=[A.Vector(*p) for p in profile['points']]
    o.Label='Top transverse rib Z591.64 - measured profile';return o
