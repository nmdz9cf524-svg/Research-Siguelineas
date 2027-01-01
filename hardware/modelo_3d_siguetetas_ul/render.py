"""Imágenes del modelo con VTK, sin pantalla. render.py usa Robot.P; también lee el STEP anterior para comparar."""
import vtk
from vtk.util.numpy_support import numpy_to_vtk
import numpy as np
def actor(shape, color, tol=.15, op=1.):
    v, t = shape.tessellate(tol, .3); pd = vtk.vtkPolyData(); P = vtk.vtkPoints(); P.SetData(numpy_to_vtk(np.array([(q.x, q.y, q.z) for q in v], float), deep=1)); pd.SetPoints(P)
    c = vtk.vtkCellArray()
    for a in t: c.InsertNextCell(3, a)
    pd.SetPolys(c); n = vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.SetFeatureAngle(30); m = vtk.vtkPolyDataMapper(); m.SetInputConnection(n.GetOutputPort())
    A = vtk.vtkActor(); A.SetMapper(m); q = A.GetProperty(); q.SetColor(*color); q.SetOpacity(op); q.SetAmbient(.25); q.SetDiffuse(.75); q.SetSpecular(.15); return A
def foto(piezas, sale, ojo, foco, arriba=(0, 0, 1), escala=130, tam=(1600, 1000)):
    """piezas: [(shape, color, opacidad)]; proyección paralela: misma escala en todas las imágenes"""
    r = vtk.vtkRenderer(); r.SetBackground(.97, .97, .96)
    for s, c, o in piezas: r.AddActor(actor(s, c, op=o))
    w = vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(8); w.SetSize(*tam); w.AddRenderer(r)
    k = r.GetActiveCamera(); k.SetFocalPoint(*foco); k.SetPosition(*[f + o * 1000 for f, o in zip(foco, ojo)]); k.SetViewUp(*arriba); k.ParallelProjectionOn(); k.SetParallelScale(escala); r.ResetCameraClippingRange()
    w.Render(); i = vtk.vtkWindowToImageFilter(); i.SetInput(w); i.ReadFrontBufferOff(); g = vtk.vtkPNGWriter(); g.SetFileName(sale); g.SetInputConnection(i.GetOutputPort()); g.Write()
