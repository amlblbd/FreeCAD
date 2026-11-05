"""Ninth transverse rib with its own measured profile and stable name."""
import FreeCAD as A
import TransverseRib
def create(d,profile):
    o=d.addObject('PartDesign::FeaturePython','NinthTransverseRib');TransverseRib.Rib(o)
    o.DatumX,o.DatumY,o.DatumZ=profile['datum'];o.Outline=[A.Vector(*p) for p in profile['points']]
    o.Label='Ninth transverse rib Z145.64 - measured profile';return o
