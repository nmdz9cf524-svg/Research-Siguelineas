"""Lee el STEP ensamblado del CAD: devuelve [(nombre, sólido cadquery)] ya colocados."""
import cadquery as cq
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TopLoc import TopLoc_Location
def leer(ruta):
    doc = TDocStd_Document(TCollection_ExtendedString('x')); r = STEPCAFControl_Reader(); r.SetNameMode(True)
    assert r.ReadFile(str(ruta)) == 1; r.Transfer(doc); T = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); o = []
    def nombre(l):
        n = TDataStd_Name(); return n.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(), n) else ''
    def baja(l, loc, nom):
        ref = TDF_Label()
        if XCAFDoc_ShapeTool.IsReference_s(l):
            XCAFDoc_ShapeTool.GetReferredShape_s(l, ref); loc = loc.Multiplied(XCAFDoc_ShapeTool.GetLocation_s(l)); return baja(ref, loc, nombre(ref) or nombre(l))
        if XCAFDoc_ShapeTool.IsAssembly_s(l):
            q = TDF_LabelSequence(); XCAFDoc_ShapeTool.GetComponents_s(l, q)
            for i in range(1, q.Length() + 1): baja(q.Value(i), loc, nom)
            return
        s = cq.Shape.cast(XCAFDoc_ShapeTool.GetShape_s(l).Moved(loc))
        for k in s.Solids(): o.append((nombre(l) or nom, k))
    q = TDF_LabelSequence(); T.GetFreeShapes(q)
    for i in range(1, q.Length() + 1): baja(q.Value(i), TopLoc_Location(), nombre(q.Value(i)))
    return o
if __name__ == '__main__':
    import sys
    for n, s in leer(sys.argv[1]):
        b = s.BoundingBox(); print(f'{n:34s} {s.Volume():9.1f} [{b.xmin:.1f},{b.xmax:.1f}] [{b.ymin:.1f},{b.ymax:.1f}] [{b.zmin:.1f},{b.zmax:.1f}]')
