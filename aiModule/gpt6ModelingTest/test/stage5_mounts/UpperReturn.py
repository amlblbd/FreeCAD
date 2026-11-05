"""Measured-section engineering approximation of the upper seat right return."""
import FreeCAD as A,Part
# X/Y points relative to the mounting-seat datum; no reference face attachment.
SECTIONS=[(0.0, [(5.593, -0.223), (6.234, -0.647), (7.101, -0.86), (8.067, -0.718), (8.91, -0.208), (9.467, 0.518), (9.725, 1.276)]), (0.272, [(5.931, -0.145), (6.598, -0.457), (7.428, -0.555), (8.296, -0.347), (9.039, 0.157), (9.537, 0.839), (9.773, 1.55)]), (0.672, [(6.427, -0.064), (7.079, -0.229), (7.831, -0.198), (8.576, 0.076), (9.197, 0.567), (9.617, 1.189), (9.824, 1.839)]), (0.872, [(6.708, -0.038), (7.35, -0.13), (8.058, -0.034), (8.737, 0.278), (9.296, 0.778), (9.666, 1.376), (9.848, 1.975)]), (1.0, [(7.07, -0.02), (7.685, -0.023), (8.33, 0.146), (8.922, 0.489), (9.387, 0.961), (9.697, 1.497), (9.861, 2.049)])]
class Return:
    def __init__(self,o):
        o.Proxy=self
        for n in ['DatumX','DatumY','DatumZ']:
            o.addProperty('App::PropertyDistance',n,'Datums')
        for n,v in [('Height',5.),('RootOverlap',.25),('BackDepth',3.2),('FrontPlateDepth',2.4)]:
            o.addProperty('App::PropertyLength',n,'Dimensions');setattr(o,n,v)
        o.addProperty('App::PropertyFloat','WidthScale','Dimensions');o.WidthScale=1.
        for n,v in [('StartX',5.319),('TopStartX',6.65)]:
            o.addProperty('App::PropertyDistance',n,'Datums');setattr(o,n,v)
    def execute(self,o):
        v=lambda n:getattr(o,n).Value
        if not (v('Height')>0 and .9<o.WidthScale<1.2 and 0<v('RootOverlap')<.5 and v('BackDepth')>v('FrontPlateDepth')>0):raise ValueError('Invalid return dimensions')
        wires=[]
        for t,curve in SECTIONS:
            left=v('StartX')+(v('TopStartX')-v('StartX'))*t-v('RootOverlap')
            points=[(left,0)]+[(left+(x-left)*o.WidthScale,y) for x,y in curve]+[(10.1,v('BackDepth')),(7.6,v('BackDepth')),(7.3,v('FrontPlateDepth')),(left,v('FrontPlateDepth'))]
            q=[A.Vector(x,y,t*v('Height')) for x,y in points];wires.append(Part.makePolygon(q+[q[0]]))
        s=Part.makeLoft(wires,True,True).removeSplitter()
        if s.Volume<0:s.reverse()
        if not s.isValid() or len(s.Solids)!=1:raise ValueError('Invalid return solid')
        o.Shape=s;o.Placement=A.Placement(A.Vector(v('DatumX'),v('DatumY'),v('DatumZ')),A.Rotation())
def create(d,seat):
    o=d.addObject('PartDesign::FeaturePython','UpperRightReturn');Return(o)
    for n,expr in [('DatumX','DatumX'),('DatumY','DatumY'),('DatumZ','DatumZ'),('StartX','RightAuxStart'),('TopStartX','RightAuxTop'),('Height','AuxSlotHeight')]:
        o.setExpression(n,seat.Name+'.'+expr)
    o.Label='Upper right front-to-side return - section approximation';return o
