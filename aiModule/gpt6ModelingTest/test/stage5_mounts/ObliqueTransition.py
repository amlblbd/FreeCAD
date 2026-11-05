import FreeCAD as A,Part
class Transition:
 def __init__(self,o):
  o.Proxy=self
  o.addProperty('App::PropertyLength','EndOverlap','Dimensions');o.EndOverlap=.4
 def execute(self,o):
  e=o.EndOverlap.Value
  # Measured end sections, with explicit overlap into both ribs.
  a=[A.Vector(-66.757+e,y,z) for y,z in [(8.91,116.061537),(14.1,116.061537),(14.1,117.061537),(8.91,117.061537)]]
  b=[A.Vector(x-.810475*e,y,z+.585773*e) for x,y,z in [(-70.27175,7.65,117.198687),(-70.27175,12.9,117.198687),(-69.685977,12.9,118.009162),(-69.685977,7.65,118.009162)]]
  o.Shape=Part.makeLoft([Part.makePolygon(p+[p[0]]) for p in [a,b]],True,True)
