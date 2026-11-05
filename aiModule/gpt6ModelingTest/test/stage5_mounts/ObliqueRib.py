import FreeCAD as A,Part
class Rib:
 def __init__(self,o):
  o.Proxy=self
  o.addProperty('App::PropertyLength','Thickness','Dimensions');o.Thickness=1
  o.addProperty('App::PropertyVectorList','Outline','Profile')
 def execute(self,o):
  if o.Thickness.Value<=0:raise ValueError('Thickness must be positive')
  p=list(o.Outline)
  if (p[-1]-p[0]).Length>1e-7:p.append(p[0])
  o.Shape=Part.Face(Part.makePolygon(p)).extrude(A.Vector(0,0,o.Thickness.Value))
