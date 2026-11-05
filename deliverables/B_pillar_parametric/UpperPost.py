"""Named upper locating post using the validated cruciform profile."""
import ClipPost
def create(doc,seat):
    o=doc.addObject('PartDesign::FeaturePython','UpperForwardPost');ClipPost.Post(o)
    for name,expr in {'DatumX':'DatumX + '+seat.Name+'.CrossX','DatumZ':'DatumZ + '+seat.Name+'.CrossHeight','DatumY':'DatumY','Angle':'CrossAngle','BaseSpan':'CrossLength','BaseThickness':'CrossWidth','RootEmbed':'Wall'}.items():
        o.setExpression(name,seat.Name+'.'+expr)
    o.Label='Upper forward cruciform post - linked to upper seat'
    return o
