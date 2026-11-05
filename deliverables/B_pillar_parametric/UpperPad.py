"""Upper seat lower pad, with independent datum expressions."""
import LowerPad
def create(d,seat):
    o=d.addObject('PartDesign::FeaturePython','UpperFrontPad');LowerPad.Pad(o)
    for name,expr in [('DatumX',seat.Name+'.DatumX + '+o.Name+'.OffsetX'),('DatumY',seat.Name+'.DatumY'),('DatumZ',seat.Name+'.DatumZ'),('Embed',seat.Name+'.Wall')]:
        o.setExpression(name,expr)
    o.Label='Upper seat lower front pad - simplified edge transitions'
    return o
