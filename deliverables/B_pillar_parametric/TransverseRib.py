import FreeCAD as A,Part
class Rib:
    def __init__(self,o):
        o.Proxy=self
        for n in ['DatumX','DatumY','DatumZ']:o.addProperty('App::PropertyDistance',n,'Rib datums')
        for n,v in [('Thickness',1.),('ConnectionAllowance',.35)]:
            o.addProperty('App::PropertyLength',n,'Rib dimensions');setattr(o,n,v)
        o.addProperty('App::PropertyVectorList','Outline','Rib profile')
    def execute(self,o):
        if o.Thickness.Value<=0 or len(o.Outline)<3:raise ValueError('Invalid rib dimensions')
        pts=[A.Vector(p.x,p.y,0) for p in o.Outline]
        face=Part.Face(Part.makePolygon(pts+[pts[0]]))
        if o.ConnectionAllowance.Value>0:face=face.makeOffset2D(o.ConnectionAllowance.Value,2)
        s=face.extrude(A.Vector(0,0,o.Thickness.Value)).removeSplitter()
        if s.Volume<0:s.reverse()
        if not s.isValid() or len(s.Solids)!=1:raise ValueError('Rib is not a valid single solid')
        o.Shape=s;o.Placement=A.Placement(A.Vector(o.DatumX.Value,o.DatumY.Value,o.DatumZ.Value),A.Rotation())
def create(d,profile):
    o=d.addObject('PartDesign::FeaturePython','TypicalTransverseRib');Rib(o)
    o.DatumX,o.DatumY,o.DatumZ=profile['datum'];o.Outline=[A.Vector(*p) for p in profile['points']]
    o.Label='Typical transverse rib Z336.64 - datum and sampled profile';return o
