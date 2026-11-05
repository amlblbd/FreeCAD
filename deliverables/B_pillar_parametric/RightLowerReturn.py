"""Measured-section engineering approximation of the lower right return."""
import FreeCAD as A,Part
# X/Y points relative to the mounting-seat datum; no reference face attachment.
SECTIONS=[
 (0.,[(5.674,-.129),(6.332,-.532),(7.173,-.717),(8.122,-.563),(8.953,-.051),(9.502,.673),(9.749,1.413)]),
 (.272,[(6.043,-.078),(6.716,-.359),(7.522,-.426),(8.367,-.202),(9.084,.301),(9.565,.970),(9.794,1.667)]),
 (.672,[(6.585,-.028),(7.228,-.153),(7.952,-.088),(8.659,.202),(9.246,.689),(9.642,1.294),(9.839,1.922)]),
 (.872,[(6.906,-.014),(7.527,-.057),(8.197,.075),(8.831,.401),(9.343,.886),(9.685,1.454),(9.858,2.028)]),
 (1.,[(7.354,-.001),(7.919,.053),(8.483,.245),(8.999,.576),(9.417,1.020),(9.707,1.531),(9.864,2.066)])]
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
    o=d.addObject('PartDesign::FeaturePython','RightLowerReturn');Return(o)
    for n,expr in [('DatumX','DatumX'),('DatumY','DatumY'),('DatumZ','DatumZ'),('StartX','RightAuxStart'),('TopStartX','RightAuxTop'),('Height','AuxSlotHeight')]:
        o.setExpression(n,'AsymmetricMount.'+expr)
    o.Label='Right lower front-to-side return - section approximation';return o
