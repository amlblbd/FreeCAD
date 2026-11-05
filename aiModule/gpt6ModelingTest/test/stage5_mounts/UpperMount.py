"""Upper asymmetric mounting seat using the verified datum-based seat template."""
import AsymmetricMount
def create(d,shell):
    o=d.addObject('PartDesign::FeaturePython','UpperAsymmetricMount');AsymmetricMount.Mount(o)
    o.DatumX=61.31256;o.DatumY=-8.716769;o.DatumZ=524.938786
    o.SupportShell=None;o.Depth=29.5;o.RootOverlap=1.;o.RootSlopeX=.105;o.RootSlopeZ=.055
    o.Label='Upper asymmetric mounting seat body'
    o.Construction='Upper seat body: datum positioned, planar root terminates inside measured support shell; post and lower details pending. No face-index attachment.'
    return o
