#include <Windows.h>
#include <BRepTools.hxx>
#include <BRep_Builder.hxx>
#include <BRepCheck_Analyzer.hxx>
#include <BOPAlgo_MakerVolume.hxx>
#include <TopExp_Explorer.hxx>
#include <Standard_Failure.hxx>
#include <iostream>
int main(int argc,char**argv){
 SetErrorMode(SEM_FAILCRITICALERRORS|SEM_NOGPFAULTERRORBOX);
 if(argc!=3)return 2;
 try{
  BRep_Builder b;TopoDS_Shape s;if(!BRepTools::Read(s,argv[1],b))return 3;
  BOPAlgo_MakerVolume maker;maker.SetRunParallel(true);maker.SetIntersect(true);maker.SetAvoidInternalShapes(true);
  for(TopExp_Explorer f(s,TopAbs_FACE);f.More();f.Next())maker.AddArgument(f.Current());
  maker.Perform();if(maker.HasErrors()){maker.DumpErrors(std::cerr);return 4;}
  auto result=maker.Shape();if(result.IsNull())return 5;
  BRepTools::Write(result,argv[2]);int n=0;for(TopExp_Explorer it(result,TopAbs_SOLID);it.More();it.Next())++n;
  std::cout<<"solids="<<n<<'\n';return n==1&&BRepCheck_Analyzer(result).IsValid()?0:6;
 }catch(const Standard_Failure&e){std::cerr<<e.GetMessageString();return 7;}
}
