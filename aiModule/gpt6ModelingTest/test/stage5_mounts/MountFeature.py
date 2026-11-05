"""Datum-based mounting hood. No face indices or mapped support references."""
import math
import FreeCAD as A
import Part

def profile(width,height,radius,y,zbase=0):
    r=min(radius,width/2-.01,height-.01);a=width/2
    def v(x,z):return A.Vector(x,y,z+zbase)
    q=math.sqrt(.5)
    edges=[Part.makeLine(v(-a,0),v(a,0)),Part.makeLine(v(a,0),v(a,height-r)),
           Part.Arc(v(a,height-r),v(a-r+r*q,height-r+r*q),v(a-r,height)).toShape(),
           Part.makeLine(v(a-r,height),v(-a+r,height)),
           Part.Arc(v(-a+r,height),v(-a+r-r*q,height-r+r*q),v(-a,height-r)).toShape(),
           Part.makeLine(v(-a,height-r),v(-a,0))]
    return Part.Wire(edges)

class Mount:
    def __init__(self,obj):
        obj.Proxy=self
        for name,value in [('DatumX',134.31256),('DatumY',-12.716769),('DatumZ',411.338786),
                           ('FrontWidth',14.804502),('FrontHeight',15.302251),('Wall',2.5),
                           ('Depth',26.613871),('RootOverlap',.8),('OuterRadius',5.),('HoleRadius',4.6),
                           ('HoleHeight',8.2),('SlotMouthWidth',8.76),('SlotNeckWidth',5.4),('SlotNeckHeight',3.45)]:
            obj.addProperty('App::PropertyDistance' if name.startswith('Datum') else 'App::PropertyLength',name,'Mount parameters');setattr(obj,name,value)
        obj.addProperty('App::PropertyAngle','Draft','Mount parameters');obj.Draft=10
        obj.addProperty('App::PropertyFloat','RootSlopeX','Mount parameters');obj.RootSlopeX=-.1664
        obj.addProperty('App::PropertyFloat','RootSlopeZ','Mount parameters');obj.RootSlopeZ=.0383
        obj.addProperty('App::PropertyString','Construction','Audit')
        obj.Construction='Local X width, +Y toward shell, +Z height. Independent datum and dimensional parameters; no face-index references.'
    def execute(self,o):
        v=lambda n:getattr(o,n).Value
        w,h,t,d=v('FrontWidth'),v('FrontHeight'),v('Wall'),v('Depth')
        if min(w,h,t,d,v('HoleRadius'))<=0 or d<=2*t or w<=2*v('HoleRadius'):
            raise ValueError('Invalid mounting-seat dimensions')
        draft=math.tan(math.radians(o.Draft.Value));root=t*.8263518
        extent=d+v('RootOverlap')
        def rear(wi,he,ra,y,zbase=0):
            wire=profile(wi,he,ra,y,zbase)
            matrix=A.Matrix();matrix.A21=o.RootSlopeX;matrix.A23=o.RootSlopeZ;matrix.A24=-o.RootSlopeZ*v('HoleHeight')
            return wire.transformGeometry(matrix)
        # Rounded front profile flares into two side webs and a roof.
        outer=Part.makeLoft([profile(w,h,t,0),profile(w+2*t,h+t,v('OuterRadius'),root),
                            rear(w+2*t+2*draft*(extent-root),h+t+draft*(extent-root),v('OuterRadius'),extent)],True,True)
        # Lower opening continues below the seat datum; no unintended bottom wall.
        inner=Part.makeLoft([profile(w,h+1,t,t,-1),
                            rear(w+2*draft*(extent+1-t),h+1+draft*(extent+1-t),t,extent+1,-1)],True,True)
        hood=outer.cut(inner)
        hole=Part.makeCylinder(v('HoleRadius'),t+2,A.Vector(0,-1,v('HoleHeight')),A.Vector(0,1,0))
        m,n,zh=v('SlotMouthWidth')/2,v('SlotNeckWidth')/2,v('SlotNeckHeight')
        poly=[A.Vector(-m,-1,-1),A.Vector(m,-1,-1),A.Vector(n,-1,zh),
              A.Vector(n,-1,v('HoleHeight')),A.Vector(-n,-1,v('HoleHeight')),A.Vector(-n,-1,zh)]
        slot=Part.Face(Part.makePolygon(poly+[poly[0]])).extrude(A.Vector(0,t+2,0))
        hood=hood.cut(hole.fuse(slot)).removeSplitter()
        if not hood.isValid() or len(hood.Solids)!=1:raise ValueError('Seat construction did not produce one valid solid')
        o.Shape=hood
        o.Placement=A.Placement(A.Vector(v('DatumX'),v('DatumY'),v('DatumZ')),A.Rotation())
    def dumps(self):return None
    def loads(self,state):pass

def create(doc):
    obj=doc.addObject('PartDesign::FeaturePython','TypicalMount');Mount(obj);return obj
