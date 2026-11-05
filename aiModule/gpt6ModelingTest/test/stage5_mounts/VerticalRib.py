import FreeCAD as A
import TransverseRib
def create(d,profile):
 o=d.addObject('PartDesign::FeaturePython','VerticalRib');Rib(o)
 # Local XY is global YZ; local thickness axis is global +X.
 o.DatumX,o.DatumY,o.DatumZ=profile['datum'];o.Outline=[A.Vector(*p) for p in profile['points']]
 return o
class Rib(TransverseRib.Rib):
 def execute(self,o):
  super().execute(o)
  m=A.Matrix();m.A11,m.A21,m.A31=0,1,0;m.A12,m.A22,m.A32=0,0,1;m.A13,m.A23,m.A33=1,0,0
  o.Placement=A.Placement(A.Vector(o.DatumX.Value,o.DatumY.Value,o.DatumZ.Value),A.Rotation(m))
