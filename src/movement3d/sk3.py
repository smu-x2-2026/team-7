import vtk,os,re,math,cv2,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
B='/home/user/kevin-mattheus-moerman/bodyparts3d/assets/BodyParts3D_data/'
N=dict(l.rstrip('\n').split('\t')[:2] for l in open(B+'parts_list_e.txt',encoding='utf8',errors='replace') if '\t' in l)
F={N[f[:-4]]:f for f in os.listdir(B+'stl') if f[:-4] in N}
RX=re.compile(r'^(atlas|axis|mandible|manubrium|body of sternum|xiphoid process|sacrum|coccyx|ethmoid|vomer|frontal bone|occipital bone|sphenoid bone|hyoid bone)$|vertebra$|rib$|costal cartilage$|^(right|left) (clavicle|scapula|humerus|radius|ulna|hip bone|femur|patella|tibia|fibula|talus|calcaneus|capitate|hamate|lunate|scaphoid|trapezium|trapezoid|triquetral|pisiform|maxilla)$|(metacarpal|metatarsal|cuneiform|cuboid|parietal|temporal|zygomatic|nasal|lacrimal|palatine) bone|navicular bone|phalanx|tooth$|nasal concha$|intervertebral disk')
BN=sorted(n for n in F if RX.search(n) and 'left costal cartilage'!=n and 'right costal cartilage'!=n)
SM={}
def sm(n):
    if n in SM:return SM[n]
    q='/tmp/b3/c/'+F[n][:-4]+'.vtp'
    if not os.path.exists(q):
        r=vtk.vtkSTLReader();r.SetFileName(B+'stl/'+F[n]);r.Update();p=r.GetOutput()
        if p.GetNumberOfPolys()>45000:
            d=vtk.vtkQuadricDecimation();d.SetInputData(p);d.SetTargetReduction(1-45000/p.GetNumberOfPolys());d.Update();p=d.GetOutput()
        s=vtk.vtkWindowedSincPolyDataFilter();s.SetInputData(p);s.SetNumberOfIterations(40);s.SetPassBand(.035 if not re.search('tooth|phal|carp|nasal|lacr|ethm|conch',n) else .09);s.NonManifoldSmoothingOn();s.NormalizeCoordinatesOn();s.Update()
        m=vtk.vtkPolyDataNormals();m.SetInputData(s.GetOutput());m.SplittingOff();m.AutoOrientNormalsOn();m.ConsistencyOn();m.Update()
        w=vtk.vtkXMLPolyDataWriter();w.SetFileName(q);w.SetInputData(m.GetOutput());w.Write()
    r=vtk.vtkXMLPolyDataReader();r.SetFileName(q);r.Update();SM[n]=r.GetOutput();return SM[n]
def pts(n):return vtk_to_numpy(sm(n).GetPoints().GetData()).astype(float)
def act(n,rgb,lit,T=None):
    m=vtk.vtkPolyDataMapper();m.SetInputData(sm(n));m.ScalarVisibilityOff();a=vtk.vtkActor();a.SetMapper(m);k=a.GetProperty();k.SetColor(*rgb)
    if lit:k.SetSpecular(0);k.SetAmbient(.12);k.SetDiffuse(.82);k.SetInterpolationToPhong()
    else:k.LightingOff()
    if T is not None and n in T:
        M=vtk.vtkMatrix4x4();[M.SetElement(i,j,T[n][i,j]) for i in range(4) for j in range(4)];a.SetUserMatrix(M)
    return a
class Win:
    def __init__(s,w,h):s.w,s.h=w,h;s.W=vtk.vtkRenderWindow();s.W.SetOffScreenRendering(1);s.W.SetMultiSamples(0);s.W.SetSize(w,h)
    def shot(s,items,cam,z=False):
        ren=vtk.vtkRenderer();ren.SetBackground(1,1,1);ren.SetAutomaticLightCreation(0);[ren.AddActor(a) for a in items];f,p,sc,up=cam;c=ren.GetActiveCamera();c.SetFocalPoint(*f);c.SetPosition(*p);c.SetViewUp(*up);c.ParallelProjectionOn();c.SetParallelScale(sc)
        for pos,i in [((-.6,.9,1.2),.78),((1,.2,.6),.22),((-1,-.5,.4),.14),((0,-1,.6),.12)]:
            l=vtk.vtkLight();l.SetLightTypeToCameraLight();l.SetPosition(*pos);l.SetFocalPoint(0,0,0);l.SetIntensity(i);ren.AddLight(l)
        s.W.AddRenderer(ren);ren.ResetCameraClippingRange();s.W.Render();g=vtk.vtkWindowToImageFilter();g.SetInput(s.W);g.ReadFrontBufferOff();g.Update();im=vtk_to_numpy(g.GetOutput().GetPointData().GetScalars()).reshape(s.h,s.w,3)[::-1,:,::-1].copy();Z=None
        if z:
            n,f=c.GetClippingRange();g=vtk.vtkWindowToImageFilter();g.SetInput(s.W);g.SetInputBufferTypeToZBuffer();g.ReadFrontBufferOff();g.Update();v=vtk_to_numpy(g.GetOutput().GetPointData().GetScalars()).reshape(s.h,s.w)[::-1].astype(np.float32);Z=(n+v*(f-n),v>=.99999)
        s.W.RemoveRenderer(ren);return im,Z
WN={}
def grad(S,stops):x=[s[0] for s in stops];return np.dstack([np.interp(S,x,[s[1][i] for s in stops]) for i in(2,1,0)])
BN2=[(0,(104,120,138)),(.22,(140,154,170)),(.45,(186,196,207)),(.68,(219,225,231)),(.86,(235,239,242)),(1,(246,248,249))]
CAR=[(0,(110,140,170)),(.45,(168,194,218)),(.8,(206,224,240)),(1,(226,238,248))]
YEL=[(0,(150,98,10)),(.22,(196,136,20)),(.45,(236,180,40)),(.7,(250,208,70)),(.88,(255,224,104)),(1,(255,236,150))]
def draw(names,hot,cam,W,H,T=None,ss=2,lw=3):
    """투명한 배경의 그림(BGRA). hot: 노랗게 칠할 뼈(모양 그대로라 밖으로 튀어나오지 않음)"""
    w,h=W*ss,H*ss;px=2*cam[2]/h;win=WN.setdefault((w,h),Win(w,h))
    S=win.shot([act(b,(1,1,1),1,T) for b in names],cam)[0][:,:,0].astype(np.float32)/255
    col=lambda i:((i*37%200+20)/255,(i*91%200+20)/255,(i*151%200+20)/255)
    I,(Z,bg)=win.shot([act(b,col(i),0,T) for i,b in enumerate(names)],cam,True);I=I.astype(np.int16)
    K=win.shot([act(b,(1,0,0) if b in hot else (0,1,0) if re.search('disk|costal cart',b) else (0,0,0),0,T) for b in names],cam)[0]
    ye=(K[:,:,2]>127)&~bg;ca=(K[:,:,1]>127)&~bg;zz=np.where(bg,Z[~bg].max() if (~bg).any() else 0,Z);ao=np.zeros_like(Z)
    for r in(5,13,30):
        s=max(1.,r/px/2);q=max(1,int(s/3));sz=(w//q,h//q);m=cv2.GaussianBlur(cv2.resize((~bg).astype(np.float32),sz),(0,0),s/q);b=cv2.GaussianBlur(cv2.resize(np.where(bg,0,Z),sz),(0,0),s/q)/np.maximum(m,.02);m=cv2.resize(m,(w,h));b=cv2.resize(b,(w,h));ao+=np.clip((Z-b)/r,0,1)*m/3
    D=np.clip(cv2.GaussianBlur(np.where(bg,.8,S),(0,0),1.6)*1.12-.02-ao*.85,0,1)
    im=np.where(ye[...,None],grad(np.clip(D+.03,0,1),YEL),np.where(ca[...,None],grad(D,CAR),grad(D,BN2)))
    e=np.zeros((h,w),np.uint8);d=np.abs(I[:,1:]-I[:,:-1]).max(2)>6;e[:,1:]|=(d*255).astype(np.uint8);d=np.abs(I[1:]-I[:-1]).max(2)>6;e[1:]|=(d*255).astype(np.uint8)
    e[(np.abs(cv2.Laplacian(zz.astype(np.float32),cv2.CV_32F,ksize=1))>max(1.6,7*px))&~bg]=255
    e=cv2.GaussianBlur(cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(lw,lw))),(3,3),0)/255.;al=np.maximum((~bg).astype(np.float32),e);E=(e*.86)[...,None];im=np.where(bg[...,None],0,im)
    ink=np.where(ye[...,None],np.array((10,40,70)),np.array((88,58,36)));im=np.where(bg[...,None],ink,im*(1-E)+ink*E)
    a=al[...,None];o=cv2.resize((im*a).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA);A=cv2.resize(al.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)
    return np.dstack([np.clip(o/np.maximum(A[...,None],1e-3),0,255),A*255]).astype(np.uint8)
def cam(c,az,h,el=0,up=(0,0,1)):
    t,e=math.radians(az),math.radians(el);d=np.array([-math.sin(t)*math.cos(e),-math.cos(t)*math.cos(e),math.sin(e)]);c=np.array(c,float);return c,c+d*3000,h/2,up
def rot(c,ax,deg):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);t=math.radians(deg);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);R=np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K;M=np.eye(4);M[:3,:3]=R;M[:3,3]=np.array(c)-R@np.array(c);return M
def over(rgba,bg=(248,214,195)):
    a=rgba[...,3:]/255.;return (rgba[...,:3]*a+np.array(bg)*(1-a)).astype(np.uint8)
