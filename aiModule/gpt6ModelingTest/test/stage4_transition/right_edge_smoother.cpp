#define NOMINMAX
#include <Windows.h>
#include <BRepTools.hxx>
#include <BRep_Builder.hxx>
#include <BRep_Tool.hxx>
#include <BRepCheck_Analyzer.hxx>
#include <TopoDS.hxx>
#include <TopoDS_Edge.hxx>
#include <TopExp_Explorer.hxx>
#include <Geom_BSplineCurve.hxx>
#include <GeomAPI_Interpolate.hxx>
#include <TColgp_HArray1OfPnt.hxx>
#include <TColStd_HArray1OfReal.hxx>
#include <Standard_Failure.hxx>
#include <iostream>
#include <algorithm>
int main(int argc,char**argv) {
 SetErrorMode(SEM_FAILCRITICALERRORS|SEM_NOGPFAULTERRORBOX);
 if(argc!=4)return 2;
 try {
  BRep_Builder builder;TopoDS_Shape shape;
  if(!BRepTools::Read(shape,argv[1],builder))return 3;
  double bound=std::stod(argv[3]);int changed=0;
  for(TopExp_Explorer it(shape,TopAbs_EDGE);it.More();it.Next()) {
   auto edge=TopoDS::Edge(it.Current());TopLoc_Location loc;double lo,hi;
   auto original=BRep_Tool::Curve(edge,loc,lo,hi);
   if(original.IsNull()||original->Continuity()!=GeomAbs_C0)continue;
   const int n=257;Handle(TColgp_HArray1OfPnt) points=new TColgp_HArray1OfPnt(1,n);
   Handle(TColStd_HArray1OfReal) params=new TColStd_HArray1OfReal(1,n);
   for(int i=1;i<=n;++i){double u=lo+(hi-lo)*(i-1)/(n-1);points->SetValue(i,original->Value(u));params->SetValue(i,u);}
   GeomAPI_Interpolate interpolate(points,params,false,1e-10);interpolate.Perform();
   if(!interpolate.IsDone())return 4;
   auto curve=interpolate.Curve();double error=0;
   for(int i=0;i<=4096;++i){double u=lo+(hi-lo)*i/4096.;error=std::max(error,curve->Value(u).Distance(original->Value(u)));}
   std::cout<<"measured_curve_deviation="<<error<<" bound="<<bound<<'\n';
   if(error>bound)return 9;
   builder.UpdateEdge(edge,curve,loc,std::max(BRep_Tool::Tolerance(edge),error*1.05+1e-7));
   ++changed;
  }
  std::cout<<"changed_edges="<<changed<<'\n';
  if(changed!=1)return 5;
  BRepTools::Write(shape,argv[2]);return BRepCheck_Analyzer(shape).IsValid()?0:6;
 }catch(const Standard_Failure&e){std::cerr<<e.GetMessageString();return 7;}
}
