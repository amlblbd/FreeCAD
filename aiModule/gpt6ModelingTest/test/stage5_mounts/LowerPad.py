"""Datum-linked lower front pad; ruled approximation of reference edge rounds."""
import FreeCAD as A, Part
class Pad:
    def __init__(self,o):
        o.Proxy=self
        for n,v in [('DatumX',0),('DatumY',0),('DatumZ',0),('OffsetX',-9.5)]:
            o.addProperty('App::PropertyDistance',n,'Datums');setattr(o,n,v)
        for n,v in [('Width',3.656),('Height',4.5),('TopWidth',1.45),('Projection',1.5),('Embed',2.5),('FrontInset',.8),('RootBridge',.8)]:
            o.addProperty('App::PropertyLength',n,'Dimensions');setattr(o,n,v)
    def execute(self,o):
        v=lambda n:getattr(o,n).Value
        w,h,t,p,e,i=[v(n) for n in ['Width','Height','TopWidth','Projection','Embed','FrontInset']]
        if not (w>2*i and h>i and t>0 and p>.8 and e>0):raise ValueError('Invalid lower pad dimensions')
        def wire(y,pts):
            q=[A.Vector(x,y,z) for x,z in pts];return Part.makePolygon(q+[q[0]])
        root=[(0,0),(w,0),(t,h),(0,h)]
        front=[(i,0),(w-i,0),(t,h-i),(i,h-i)]
        s=Part.makeLoft([wire(-p,front),wire(-.7,root),wire(e,root)],True,True).removeSplitter()
        bridge=Part.makeBox(v('RootBridge')+t,e,h,A.Vector(-v('RootBridge'),0,0))
        s=s.fuse(bridge).removeSplitter()
        if s.Volume<0:s.reverse()
        if not s.isValid() or len(s.Solids)!=1:raise ValueError('Invalid pad solid')
        o.Shape=s;o.Placement=A.Placement(A.Vector(v('DatumX'),v('DatumY'),v('DatumZ')),A.Rotation())
def create(d,seat):
    o=d.addObject('PartDesign::FeaturePython','LowerFrontPad');Pad(o)
    for n,ex in [('DatumX','AsymmetricMount.DatumX + LowerFrontPad.OffsetX'),('DatumY','AsymmetricMount.DatumY'),('DatumZ','AsymmetricMount.DatumZ')]:o.setExpression(n,ex)
    o.Label='Lower front pad - simplified edge transitions';return o
