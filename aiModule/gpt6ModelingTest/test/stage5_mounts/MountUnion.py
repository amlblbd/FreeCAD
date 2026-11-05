"""Parameter-linked solid union without propagating unused face-name histories."""
import Part
class Union:
    def __init__(self,obj):
        obj.Proxy=self
        obj.addProperty('App::PropertyLink','Base','Mount union')
        obj.addProperty('App::PropertyLink','Tool','Mount union')
        obj.addProperty('App::PropertyLength','Tolerance','Mount union');obj.Tolerance=.001
    def execute(self,obj):
        if not obj.Base or not obj.Tool:return
        shapes=[]
        for source in [obj.Base,obj.Tool]:
            shape=Part.Shape();shape.importBrepFromString(source.Shape.exportBrepToString())
            if len(shape.Solids)!=1:raise ValueError('Union input must contain one solid')
            shapes.append(shape.Solids[0])
        result=shapes[0].fuse(shapes[1],obj.Tolerance.Value)
        if not result.isValid() or len(result.Solids)!=1:raise ValueError('Mount union failed')
        obj.Shape=result
    def dumps(self):return None
    def loads(self,state):pass
