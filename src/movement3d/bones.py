from rig import *
import json,sys,pickle
# 볼기뼈를 엉덩뼈, 궁둥뼈, 두덩뼈로 나눔
FM={}
def split(s):
    n=f'{s} hip bone';p=sm(n);q=pts(n);x=1 if s=='left' else -1;J=LJ if s=='left' else RJ;c=J['hip'];from vtk.util.numpy_support import numpy_to_vtk
    y,z=q[:,1]-c[1],q[:,2]-c[2]
    il=z-10+.12*y            # 절구 위쪽 2/5 위는 엉덩뼈
    a=math.radians(205);pu=-(y+8)*1.0-(z+20)*.35   # 앞은 두덩뼈, 뒤는 궁둥뼈
    for nm,f in(('ilium',il),('pubis',np.minimum(-il,pu)),('ischium',np.minimum(-il,-pu))):
        r=vtk.vtkPolyData();r.ShallowCopy(p);v=numpy_to_vtk(f.astype(np.float32),deep=1);v.SetName('f');r.GetPointData().SetScalars(v);k=vtk.vtkClipPolyData();k.SetInputData(r);k.SetValue(0);k.Update();o=k.GetOutput();o.GetPointData().SetScalars(None);SM[f'{s} {nm}']=o;BN.append(f'{s} {nm}')
    BN.remove(n)
split('right');split('left')
def tail(z0):
    p=sm('sacrum');q=pts('sacrum');from vtk.util.numpy_support import numpy_to_vtk
    for nm,f in(('coccyx',z0-q[:,2]),('sacrum',q[:,2]-z0)):
        r=vtk.vtkPolyData();r.ShallowCopy(p);v=numpy_to_vtk(f.astype(np.float32),deep=1);r.GetPointData().SetScalars(v);k=vtk.vtkClipPolyData();k.SetInputData(r);k.SetValue(0);k.Update();o=k.GetOutput();o.GetPointData().SetScalars(None);SM[nm]=o
    if 'coccyx' not in BN:BN.append('coccyx')
if 'coccyx' not in BN:tail(826)
g=lambda rx:G(rx)
D={'frontal':'^frontal','parietal':'parietal bone','temporal':'temporal bone','occipital':'^occipital','zygomatic':'zygomatic','nasal':'(right|left) nasal bone','maxilla':'maxilla$|upper .*tooth','mandible':'^mandible|lower .*tooth','atlas':'^atlas$','axis':'^axis$','cerv37':'(third|fourth|fifth|sixth|seventh) cervical vertebra$','thoracic':'thoracic vertebra$','lumbar':'lumbar vertebra$','sacrum':'^sacrum$','coccyx':'^coccyx$','sternum':'manub|body of sternum|xiph','clavicle':'clavicle$','scapula':'scapula$','humerus':'humerus$','radius':'radius$','ulna':'ulna$','carpals':'(capitate|hamate|lunate|scaphoid|trapezium|trapezoid|triquetral|pisiform)$','metacarpals':'metacarpal bone$','phal_h':'phalanx of .*(finger|thumb)$','femur':'femur$','patella':'patella$','tibia':'tibia$','fibula':'fibula$','tarsals':'(talus|calcaneus|cuboid)$|cuneiform|cuboid|navicular','metatarsals':'metatarsal bone$','phal_f':'phalanx of .*toe$','ischium':'ischium$','pubis':'pubis$','ilium':'ilium$','rib1':'first rib$','ribs':'(second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth) rib$'}
D={k:G(v) for k,v in D.items()}
ALLB=sorted(BN)
