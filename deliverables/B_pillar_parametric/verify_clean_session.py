import sys,json,hashlib,importlib
from pathlib import Path
import FreeCAD as A
P=Path(__file__).resolve().parent
sys.path=[str(P)]+[p for p in sys.path if 'stage5_mounts' not in p and p not in ['', '.']]
modules=['AsymmetricMount', 'ClipPost', 'EighthRib', 'FifthRib', 'FourthRib', 'LowerPad', 'MountFeature', 'MountUnion', 'NinthRib', 'ObliqueRib', 'ObliqueTransition', 'RightLowerReturn', 'SecondRib', 'SeventhRib', 'SixthRib', 'TenthRib', 'ThirdRib', 'TopDetailsUnion', 'TopRib', 'TransverseRib', 'UpperMount', 'UpperPad', 'UpperPost', 'UpperReturn', 'VerticalRib']
loaded={}
for name in modules:
 m=importlib.import_module(name);assert Path(m.__file__).resolve().parent==P;loaded[name]=str(Path(m.__file__).name)
proof=json.loads((P/'validation_parameter_entry.json').read_text());path=P/proof['file'];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();assert sha(path)==proof['sha256']
d=A.openDocument(str(path));d.ShellWithTopDetails.touch();d.recompute()
s=d.ShellWithTopDetails.Shape;s.check(True);assert s.isValid() and s.isClosed() and len(s.Solids)==1
entries=json.loads((P/'parameter_map.json').read_text())['inputs']
for e in entries:
 o=d.getObject(e['object']);assert abs(float(getattr(o,e['property']))-e['initial_value'])<1e-8
 assert dict(o.ExpressionEngine)[e['property']]==e['expression']
assert not any('Invalid' in str(o.State) for o in d.Objects)
A.closeDocument(d.Name);assert sha(path)==proof['sha256']
r=dict(passed=True,file=path.name,sha256=proof['sha256'],freecad_version=A.Version(),modules=loaded,parameters_checked=len(entries),valid=True,closed=True,solids=1,faces=len(s.Faces),scope='Fresh FreeCADCmd process, independent directory, local modules, default recompute and BOP check; GUI macro not visually tested')
(P/'clean_session_validation.json').write_text(json.dumps(r,indent=2))
