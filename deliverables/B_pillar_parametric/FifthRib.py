"""Fifth transverse rib with its own measured profile and stable name."""
import FreeCAD as A
import TransverseRib
def create(d,profile):
    o=d.addObject('PartDesign::FeaturePython','FifthTransverseRib');TransverseRib.Rib(o)
    o.DatumX,o.DatumY,o.DatumZ=profile['datum'];o.Outline=[A.Vector(*p) for p in profile['points']]
    o.Label='Fifth transverse rib Z472.64 - measured profile';return o
