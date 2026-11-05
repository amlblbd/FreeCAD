"""Asymmetric mounting hood, explicit dimensions and geometric datums only."""
import math
import FreeCAD as A,Part
import MountFeature
class Mount(MountFeature.Mount):
    def __init__(self,o):
        super().__init__(o)
        for n in ['FrontWidth','FrontHeight','OuterRadius']:o.removeProperty(n)
        for n,val in [('LeftWidth',17.402251),('RightWidth',7.402251),('LeftHeight',25.225),('PeakHeight',26.109897),('RightHeight',15.822),
                      ('CrossHeight',20.716576),('CrossLength',9.696),('CrossWidth',2.35),('CrossExit',4.),('AuxSlotWidth',4.681),('AuxSlotHeight',5.),('AuxTaper',1.6),('RightAuxStart',5.319),('RightAuxTop',6.65)]:
            o.addProperty('App::PropertyLength',n,'Asymmetric profile');setattr(o,n,val)
        for n,val in [('PeakX',-7.5),('CrossX',-7.968091),('AuxSlotX',-10.)]:
            o.addProperty('App::PropertyDistance',n,'Asymmetric profile');setattr(o,n,val)
        o.addProperty('App::PropertyAngle','CrossAngle','Asymmetric profile');o.CrossAngle=47.36
        o.addProperty('App::PropertyLink','SupportShell','Asymmetric profile')
        o.DatumX=134.31256;o.DatumY=-13.716769;o.DatumZ=50.638786
        o.HoleHeight=9.2;o.SlotMouthWidth=9.692;o.SlotNeckHeight=4.4
        o.Construction='Asymmetric planar front, drafted support walls, keyhole, auxiliary slots and open oblique cross slot. Forward clip extension deferred. No face-index references.'
    def execute(self,o):
        v=lambda n:getattr(o,n).Value
        t=v('Wall');depth=v('Depth')+v('RootOverlap');draft=math.tan(math.radians(o.Draft.Value))
        if t<=0 or depth<=2*t or v('CrossWidth')>=v('CrossLength'):raise ValueError('Invalid asymmetric seat dimensions')
        def wire(y,expand=0,bottom=0,rear=False):
            pts=[(-v('LeftWidth')-expand,bottom),(v('RightWidth')+expand,bottom),
                 (v('RightWidth')+expand,v('RightHeight')+expand),(v('PeakX'),v('PeakHeight')+expand),
                 (-v('LeftWidth')-expand,v('LeftHeight')+expand)]
            vertices=[A.Vector(x,y+(o.RootSlopeX*x+o.RootSlopeZ*(z-v('HoleHeight')) if rear else 0),z) for x,z in pts]
            return Part.makePolygon(vertices+[vertices[0]])
        outer=Part.makeLoft([wire(0),wire(t*.82635,t),wire(depth,t+draft*(depth-t*.82635),rear=True)],True,True)
        inner=Part.makeLoft([wire(t,bottom=-1),wire(depth+1,draft*(depth+1-t),bottom=-1,rear=True)],True,True)
        body=outer.cut(inner)
        def prism(points):
            vs=[A.Vector(x,-1,z) for x,z in points]
            return Part.Face(Part.makePolygon(vs+[vs[0]])).extrude(A.Vector(0,t+2,0))
        m,n=v('SlotMouthWidth')/2,v('SlotNeckWidth')/2
        key=Part.makeCylinder(v('HoleRadius'),t+2,A.Vector(0,-1,v('HoleHeight')),A.Vector(0,1,0))
        key=key.fuse(prism([(-m,-1),(m,-1),(n,v('SlotNeckHeight')),(n,v('HoleHeight')),(-n,v('HoleHeight')),(-n,v('SlotNeckHeight'))]))
        body=body.cut(key)
        ax,aw,ah=v('AuxSlotX'),v('AuxSlotWidth'),v('AuxSlotHeight')
        body=body.cut(prism([(ax,-1),(ax+aw,-1),(ax+aw-v('AuxTaper'),ah),(ax,ah)]))
        body=body.cut(prism([(v('RightAuxStart'),-1),(v('RightWidth')+2,-1),(v('RightWidth')+2,ah),(v('RightAuxTop'),ah)]))
        angle=math.radians(o.CrossAngle.Value);cs,sn=math.cos(angle),math.sin(angle)
        def rotated(points):return [(v('CrossX')+cs*a-sn*b,v('CrossHeight')+sn*a+cs*b) for a,b in points]
        l,w=v('CrossLength')/2,v('CrossWidth')/2
        cut=prism(rotated([(-l,-w),(l+v('CrossExit'),-w),(l+v('CrossExit'),w),(-l,w)]))
        cut=cut.fuse(prism(rotated([(-w,-l),(w,-l),(w,l),(-w,l)])))
        body=body.cut(cut).removeSplitter()
        if not body.isValid() or len(body.Solids)!=1:raise ValueError('Asymmetric seat is not one valid solid')
        origin=A.Vector(v('DatumX'),v('DatumY'),v('DatumZ'))
        if o.SupportShell:
            bounds=body.BoundBox
            box=Part.makeBox(bounds.XLength+1,90,bounds.ZLength+1,A.Vector(bounds.XMin-.5,-40-origin.y,bounds.ZMin-.5))
            shell=Part.Shape();shell.importBrepFromString(o.SupportShell.Shape.exportBrepToString())
            shell.translate(-origin)
            void=box.cut(shell)
            probe=A.Vector(0,49-origin.y,10)
            back=[s for s in void.Solids if s.isInside(probe,1e-7,True)]
            if len(back)!=1:raise ValueError('Cannot uniquely identify the outside of support shell')
            if back[0].isInside(A.Vector(0,-30-origin.y,10),1e-7,True):raise ValueError('Shell does not separate front and back of trim box')
            body=body.cut(back[0]).removeSplitter()
        if not body.isValid() or len(body.Solids)!=1:raise ValueError('Shell trim failed')
        o.Shape=body;o.Placement=A.Placement(origin,A.Rotation())
