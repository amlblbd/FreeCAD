"""Cruciform locating post with a tapered lead-in; no face references."""
import math
import FreeCAD as A,Part
class Post:
    def __init__(self,o):
        o.Proxy=self
        for n,val in [('DatumX',126.344469),('DatumY',-13.716769),('DatumZ',71.355362)]:
            o.addProperty('App::PropertyDistance',n,'Post datum');setattr(o,n,val)
        for n,val in [('Projection',20.),('ShoulderDistance',12.),('BaseSpan',9.696),('BaseThickness',2.35),('TipSpan',5.),('TipThickness',2.),('RootEmbed',2.5),('RootAllowance',.1)]:
            o.addProperty('App::PropertyLength',n,'Post dimensions');setattr(o,n,val)
        for n,val in [('Angle',47.36),('ArmDraft',1.),('WallDraft',.5)]:
            o.addProperty('App::PropertyAngle',n,'Post dimensions');setattr(o,n,val)
    def execute(self,o):
        v=lambda n:getattr(o,n).Value
        length,shoulder=v('Projection'),v('ShoulderDistance')
        ad,wd=math.tan(math.radians(v('ArmDraft'))),math.tan(math.radians(v('WallDraft')))
        if not 0<shoulder<length or v('RootEmbed')<=0:raise ValueError('Invalid post lengths')
        cs,sn=math.cos(math.radians(v('Angle'))),math.sin(math.radians(v('Angle')))
        def wire(y,span,thick):
            if not 0<thick<span:raise ValueError('Cross thickness must be smaller than span')
            l,w=span/2,thick/2
            pts=[(-w,-l),(w,-l),(w,-w),(l,-w),(l,w),(w,w),(w,l),(-w,l),(-w,w),(-l,w),(-l,-w),(-w,-w)]
            ps=[A.Vector(cs*a-sn*b,y,sn*a+cs*b) for a,b in pts]
            return Part.makePolygon(ps+[ps[0]])
        embed=v('RootEmbed');extra=2*v('RootAllowance')
        rings=[wire(embed,v('BaseSpan')+2*ad*embed+extra,v('BaseThickness')+2*wd*embed+extra),
               wire(0,v('BaseSpan'),v('BaseThickness')),
               wire(-shoulder,v('BaseSpan')-2*ad*shoulder,v('BaseThickness')-2*wd*shoulder),
               wire(-length,v('TipSpan'),v('TipThickness'))]
        shape=Part.makeLoft(rings,True,True).removeSplitter()
        if shape.Volume<0:shape.reverse()
        if not shape.isValid() or len(shape.Solids)!=1:raise ValueError('Post did not form one valid solid')
        o.Shape=shape;o.Placement=A.Placement(A.Vector(v('DatumX'),v('DatumY'),v('DatumZ')),A.Rotation())
    def dumps(self):return None
    def loads(self,state):pass

def create(doc,seat):
    o=doc.addObject('PartDesign::FeaturePython','ForwardPost');Post(o)
    for name,expr in {'DatumX':'DatumX + '+seat.Name+'.CrossX','DatumZ':'DatumZ + '+seat.Name+'.CrossHeight','DatumY':'DatumY','Angle':'CrossAngle','BaseSpan':'CrossLength','BaseThickness':'CrossWidth','RootEmbed':'Wall'}.items():
        o.setExpression(name,seat.Name+'.'+expr)
    return o
