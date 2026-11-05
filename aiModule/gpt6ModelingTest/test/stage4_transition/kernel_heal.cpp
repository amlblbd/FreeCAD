// Explicit OCCT topology repair; no tolerance lowering and no disabled checks.
#include <BRepTools.hxx>
#include <BRep_Builder.hxx>
#include <BRepCheck_Analyzer.hxx>
#include <BRepLib.hxx>
#include <BRep_Tool.hxx>
#include <BRepClass3d_SolidClassifier.hxx>
#include <BRepExtrema_DistShapeShape.hxx>
#include <BRepBuilderAPI_MakeVertex.hxx>
#include <BRepBuilderAPI_Sewing.hxx>
#include <TopoDS.hxx>
#include <BRepBndLib.hxx>
#include <BOPAlgo_ArgumentAnalyzer.hxx>
#include <BOPAlgo_CheckResult.hxx>
#include <TopExp.hxx>
#include <TopTools_IndexedMapOfShape.hxx>
#include <Bnd_Box.hxx>
#include <TopExp_Explorer.hxx>
#include <TopoDS_Compound.hxx>
#include <ShapeBuild_ReShape.hxx>
#include <Windows.h>
#include <ShapeFix_Wireframe.hxx>
#include <ShapeFix_Shape.hxx>
#include <ShapeUpgrade_ShapeDivideContinuity.hxx>
#include <Standard_Failure.hxx>
#include <iostream>
#include <string>
#include <fstream>
#include <iomanip>

int main(int argc, char** argv) {
    SetErrorMode(SEM_FAILCRITICALERRORS | SEM_NOGPFAULTERRORBOX);
    if (argc != 5) { std::cerr << "input.brep output.brep small|continuity|both precision\n"; return 2; }
    try {
        TopoDS_Shape shape; BRep_Builder builder;
        if (!BRepTools::Read(shape, argv[1], builder) || shape.IsNull()) return 3;
        std::string mode(argv[3]);
        if(mode=="sample") {
            TopoDS_Shape reference;
            if(!BRepTools::Read(reference,argv[4],builder)||reference.IsNull()) return 3;
            BRepClass3d_SolidClassifier candidateClass(shape),referenceClass(reference);
            std::ifstream points(argv[2]);double x,y,z;
            std::cout << std::setprecision(12);
            while(points>>x>>y>>z) {
                gp_Pnt p(x,y,z);candidateClass.Perform(p,1e-6);referenceClass.Perform(p,1e-6);
                bool ci=candidateClass.State()==TopAbs_IN,ri=referenceClass.State()==TopAbs_IN;
                double distance=0;
                if(ci!=ri) {
                    auto vertex=BRepBuilderAPI_MakeVertex(p).Vertex();
                    BRepExtrema_DistShapeShape dist(vertex,ri?shape:reference);
                    if(dist.IsDone())distance=dist.Value();else distance=-1;
                }
                std::cout<<x<<' '<<y<<' '<<z<<' '<<ri<<' '<<ci<<' '<<distance<<'\n';
            }
            return 0;
        }
        double precision=std::stod(argv[4]);
        if(mode=="sewonly") {
            BRepBuilderAPI_Sewing sew(precision);
            for(TopExp_Explorer faces(shape,TopAbs_FACE);faces.More();faces.Next())sew.Add(faces.Current());
            sew.Perform();auto result=sew.SewedShape();
            if(result.IsNull())return 4;
            BRepTools::Write(result,argv[2]);
            std::cout<<"free_edges="<<sew.NbFreeEdges()<<" multiple_edges="<<sew.NbMultipleEdges()<<'\n';
            return sew.NbFreeEdges()==0 && sew.NbMultipleEdges()==0 ? 0 : 6;
        }
        if (mode=="measuredtolerance") {
            BOPAlgo_ArgumentAnalyzer audit; audit.SetShape1(shape);
            audit.SelfInterMode()=false; audit.CurveOnSurfaceMode()=true;
            audit.StopOnFirstFaulty()=false; audit.Perform();
            for (const auto& result: audit.GetCheckResult()) {
                if(result.GetCheckStatus()!=BOPAlgo_InvalidCurveOnSurface) continue;
                double measured=result.GetMaxDistance1();
                double required=measured*1.05+1e-7;
                if(required>precision) {std::cerr << "measured deviation exceeds bound: " << required;return 9;}
                for(const auto& item:result.GetFaultyShapes1()) {
                    if(item.ShapeType()!=TopAbs_EDGE) continue;
                    auto edge=TopoDS::Edge(item);double previous=BRep_Tool::Tolerance(edge);
                    if(required>previous) builder.UpdateEdge(edge,required);
                    std::cout << "edge_tolerance_before=" << previous << " measured_deviation=" << measured << " required=" << required << '\n';
                }
            }
            BRepTools::Write(shape,argv[2]);
            return BRepCheck_Analyzer(shape).IsValid() ? 0 : 6;
        }
        if (mode=="audit" || mode=="auditcurves") {
            BOPAlgo_ArgumentAnalyzer audit; audit.SetShape1(shape);
            audit.SetRunParallel(true);
            audit.SelfInterMode()=(mode=="audit"); audit.SmallEdgeMode()=true;
            audit.ContinuityMode()=true; audit.CurveOnSurfaceMode()=true;
            audit.StopOnFirstFaulty()=false; audit.Perform();
            TopTools_IndexedMapOfShape faces,edges;
            TopExp::MapShapes(shape,TopAbs_FACE,faces); TopExp::MapShapes(shape,TopAbs_EDGE,edges);
            for (const auto& result: audit.GetCheckResult()) {
                std::cout << "status=" << int(result.GetCheckStatus()) << " max_distance=" << result.GetMaxDistance1();
                for (const auto& item: result.GetFaultyShapes1()) {
                    std::cout << " type=" << int(item.ShapeType()) << " face=" << faces.FindIndex(item) << " edge=" << edges.FindIndex(item);
                    Bnd_Box box; BRepBndLib::Add(item,box);
                    if(!box.IsVoid()) { double a,b,c,d,e,f;box.Get(a,b,c,d,e,f);std::cout << " bbox=" << a << ',' << b << ',' << c << ',' << d << ',' << e << ',' << f; }
                }
                std::cout << '\n';
            }
            return audit.HasFaulty() ? 6 : 0;
        }
        if (mode=="sameparameter") {
            BRepLib::SameParameter(shape,1e-7,true);
            std::cout << "same_parameter_rebuilt=1" << std::endl;
        }
        if (mode=="small" || mode=="both") {
            ShapeFix_Wireframe fix(shape);
            fix.SetPrecision(precision); fix.SetMinTolerance(1e-7); fix.SetMaxTolerance(precision);
            fix.ModeDropSmallEdges()=true;
            bool changed=fix.FixSmallEdges();
            std::cout << "small_edges_changed=" << changed << " failed=" << fix.StatusSmallEdges(ShapeExtend_FAIL) << std::endl;
            shape=fix.Shape();
        }
        if (mode=="continuity" || mode=="both") {
            ShapeUpgrade_ShapeDivideContinuity split(shape);
            split.SetTolerance(1e-7); split.SetTolerance2d(1e-9);
            split.SetBoundaryCriterion(GeomAbs_C1); split.SetPCurveCriterion(GeomAbs_C1);
            split.SetSurfaceCriterion(GeomAbs_C1);
            bool changed=split.Perform();
            shape=split.Result();
            std::cout << "continuity_changed=" << changed << '\n';
        }
        if (shape.IsNull()) return 4;
        ShapeFix_Shape fix(shape); fix.SetPrecision(1e-7); fix.SetMinTolerance(1e-7); fix.SetMaxTolerance(precision);
        fix.Perform(); shape=fix.Shape();
        if (shape.IsNull()) return 5;
        BRepTools::Write(shape,argv[2]);
        bool valid=BRepCheck_Analyzer(shape).IsValid();
        std::cout << "valid=" << valid << '\n';
        return valid ? 0 : 6;
    } catch (const Standard_Failure& e) { std::cerr << e.GetMessageString() << '\n'; return 7; }
      catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 8; }
}
