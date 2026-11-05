import Part
class Union:
 def __init__(self,o):
  o.Proxy=self;o.addProperty('App::PropertyLink','Base');o.addProperty('App::PropertyLinkList','Tools')
 def execute(self,o):
  shapes=[]
  for source in [o.Base]+list(o.Tools):
   s=Part.Shape();s.importBrepFromString(source.Shape.exportBrepToString());shapes.append(s)
  s=shapes[0].multiFuse(shapes[1:],.001)
  if not s.isValid() or len(s.Solids)!=1:raise ValueError('Top details fusion failed')
  o.Shape=s
 def dumps(self):return None
 def loads(self,state):pass
