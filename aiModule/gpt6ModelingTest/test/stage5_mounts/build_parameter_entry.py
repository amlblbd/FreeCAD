import os,sys,json,hashlib
from pathlib import Path
import FreeCAD as A
H=Path(os.environ['BPILLAR_STAGE5']);sys.path.insert(0,str(H))
import MountFeature,MountUnion,AsymmetricMount,ClipPost,LowerPad,RightLowerReturn,UpperMount,UpperPost,UpperPad,UpperReturn,TransverseRib,SecondRib,ThirdRib,FourthRib,FifthRib,SixthRib,SeventhRib,EighthRib,NinthRib,TenthRib,ObliqueRib,ObliqueTransition,VerticalRib,TopRib,TopDetailsUnion
proof=json.loads((H/'validation_top_details.json').read_text());source=H/proof['file'];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();assert proof['passed'] and sha(source)==proof['sha256']
for name in list(A.listDocuments()):A.closeDocument(name)
d=A.openDocument(str(source));sheet=d.addObject('Spreadsheet::Sheet','Parameters');sheet.Label='Parameters - unified input'
headers=['Group','Parameter','Value','Unit','Target','Edit guidance']
for i,t in enumerate(headers):sheet.set(chr(65+i)+'1',t)
sheet.setStyle('A1:F1','bold','add');sheet.setBackground('A1:F1',(0.2,0.35,0.5));sheet.setForeground('A1:F1',(1.,1.,1.))
for col,width in [('A',160),('B',220),('C',140),('D',65),('E',290),('F',400)]:sheet.setColumnWidth(col,width)
row=2;mapping=[];preserved={};before={}
notes=[('Body / shell','Body and shell thickness','Stage4EngineeringShell is a geometry snapshot; edit upstream stage 3/4 and rebuild connections.'),('Editing','Yellow value cells','Input dimensions here. Large changes require renewed connection checks.'),('Dependent details','Existing expressions','Post, pad and return datums continue following their mounting seats.'),('Geometry','Sampled outlines','Outline point lists and oblique placement remain advanced feature properties.')]
for group,label,note in notes:
 sheet.set('A'+str(row),group);sheet.set('B'+str(row),label);sheet.set('C'+str(row),'INFO');sheet.set('F'+str(row),note);row+=1
mounts=['TypicalMount','MiddleMount','LowerMount','AsymmetricMount','UpperAsymmetricMount']
common=['DatumX','DatumY','DatumZ','Wall','HoleRadius','HoleHeight','Depth','RootOverlap','SlotMouthWidth','SlotNeckWidth','SlotNeckHeight']
for o in list(d.Objects):
 if o==sheet or not hasattr(o,'Shape') or o.Shape.isNull():continue
 expr=dict(getattr(o,'ExpressionEngine',[]));preserved[o.Name]=expr
 if o.Name in mounts:props=common
 elif hasattr(o,'Outline') and hasattr(o,'Thickness'):props=['DatumX','DatumY','DatumZ','Thickness','ConnectionAllowance']
 elif o.Name in ['ForwardPost','UpperForwardPost']:props=['Projection','ShoulderDistance','TipSpan','TipThickness','RootAllowance']
 elif o.Name in ['LowerFrontPad','UpperFrontPad']:props=['OffsetX','Width','Height','TopWidth','Projection','FrontInset','Embed','RootBridge']
 elif o.Name in ['RightLowerReturn','UpperRightReturn']:props=['BackDepth','FrontPlateDepth','RootOverlap','WidthScale']
 elif o.Name=='LowerObliqueTransition':props=['EndOverlap']
 else:continue
 for prop in props:
  if not hasattr(o,prop) or prop in expr:continue
  val=getattr(o,prop);num=float(val);unit='mm' if hasattr(val,'Value') else ''
  diameter=prop=='HoleRadius';shown=num*2 if diameter else num;label='HoleDiameter' if diameter else prop
  alias=o.Name+'_'+label;cell='C'+str(row);expression='Parameters.'+alias+(' / 2' if diameter else '')
  sheet.set('A'+str(row),o.Name);sheet.set('B'+str(row),label);sheet.set(cell,'='+format(shown,'.17g')+(' mm' if unit else ''));sheet.setAlias(cell,alias)
  sheet.set('D'+str(row),unit or 'ratio');sheet.set('E'+str(row),o.Name+'.'+prop)
  guidance='Recheck shell contact after moving' if prop.startswith('Datum') else 'Recheck connection / functional clearance after editing'
  if o.Name=='LowerObliqueRib':guidance='Transition does not automatically resize with thickness; recheck both ends'
  sheet.set('F'+str(row),guidance);sheet.setBackground(cell,(1.,.95,.72))
  before[o.Name+'.'+prop]=num;o.setExpression(prop,expression)
  mapping.append(dict(object=o.Name,property=prop,alias=alias,cell=cell,expression=expression,initial_value=num,display_value=shown,unit=unit));row+=1
(H/'parameter_map.json').write_text(json.dumps(dict(source=source.name,source_sha256=proof['sha256'],inputs=mapping,preserved_expressions=preserved),indent=2))
assert len(mapping)>100
r=dict(passed=False,input_sha256=proof['sha256'],input_count=len(mapping))
def save():(H/'work/build_parameter_entry.json').write_text(json.dumps(r,indent=2))
save();d.recompute()
def validate(doc):
 for e in mapping:
  o=doc.getObject(e['object']);assert abs(float(getattr(o,e['property']))-e['initial_value'])<1e-8,e
  assert dict(o.ExpressionEngine)[e['property']]==e['expression']
 for name,expressions in preserved.items():
  actual=dict(doc.getObject(name).ExpressionEngine)
  for key,value in expressions.items():assert actual[key]==value,(name,key)
 assert not any('Invalid' in str(o.State) for o in doc.Objects)
 s=doc.ShellWithTopDetails.Shape;s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
 return dict(valid=True,closed=True,solids=1,faces=len(s.Faces),expressions_verified=len(mapping))
r['assembly']=validate(d);save()
for o in d.Objects:
 if o.ViewObject:o.ViewObject.Visibility=False
if d.ShellWithTopDetails.ViewObject:d.ShellWithTopDetails.ViewObject.Visibility=True
p=H/'B_pillar_parameter_entry.FCStd';d.saveAs(str(p));A.closeDocument(d.Name)
d=A.openDocument(str(p));d.recompute();r['reload']=validate(d);A.closeDocument(d.Name)
assert sha(source)==proof['sha256'];r.update(passed=True,file=p.name,sha256=sha(p));save()
