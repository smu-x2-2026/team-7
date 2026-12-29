import sys;sys.path.insert(0,'/tmp/b3')
from rig import *
# 비치는 갈비뼈 안의 가로막. 모양은 BodyParts3D FMA13295 그대로, 결과 힘줄 색만 입힘
r=vtk.vtkSTLReader();r.SetFileName(B+'stl/FMA13295.stl');r.Update();c=vtk.vtkCleanPolyData();c.SetInputData(r.GetOutput());c.Update()
s=vtk.vtkWindowedSincPolyDataFilter();s.SetInputData(c.GetOutput());s.SetNumberOfIterations(30);s.SetPassBand(.06);s.NonManifoldSmoothingOn();s.NormalizeCoordinatesOn();s.Update()
m=vtk.vtkPolyDataNormals();m.SetInputData(s.GetOutput());m.SplittingOff();m.AutoOrientNormalsOn();m.ConsistencyOn();m.Update();SM['dia']=m.GetOutput()
RED=[(0,(84,34,28)),(.25,(136,58,46)),(.5,(184,86,68)),(.72,(212,118,96)),(.9,(230,152,130)),(1,(243,190,170))] # 채도 낮춘 다홍빛
TEN=[(0,(120,92,80)),(.3,(176,146,128)),(.6,(222,202,184)),(1,(250,242,230))]
def noise(x,seed,n=4096):
    g=np.random.default_rng(seed).random(n).astype(np.float32);i=np.floor(x).astype(int);f=x-i;return g[i%n]*(1-f)+g[(i+1)%n]*f
def make(az,el,h,cen,W=720,H=900,ss=2,al=.34):
    v=cam(cen,az,h,el);AR=set().union(*[S[k] for S in(RS,LS) for k in('hand','fore','um','scap')]);N_=sorted(b for b in BN if b not in AR);w_,h_=W*ss,H*ss;win=Win(w_,h_)
    bo=draw(N_,set(),v,w_,h_,None,ss=1,lw=3).astype(np.float32)
    Zb,bb=win.shot([act(b,(1,1,1),0) for b in N_],v,True)[1]
    S=win.shot([act('dia',(1,1,1),1)],v)[0][:,:,0].astype(np.float32)/255;Zd,bd=win.shot([act('dia',(1,1,1),0)],v,True)[1]
    f,p,sc,up=v;d=(f-p)/np.linalg.norm(f-p);rt=np.cross(d,up);rt/=np.linalg.norm(rt);u=np.cross(rt,d);yy,xx=np.mgrid[0:h_,0:w_];px=2*sc/h_
    P=p+Zd[...,None]*d+((xx-w_/2)*px)[...,None]*rt+((h_/2-yy)*px)[...,None]*u
    o=np.array([0,-110.]);dx,dy=P[...,0]-o[0],P[...,1]-o[1]
    # 갈래마다 근육 결이 가운데 힘줄에서 가장자리로 퍼짐
    an=np.arctan2(dy,dx);t=an/(2*np.pi)+.5;st=.5*noise(t*620+P[...,2]*.01,1)+.32*noise(t*1500,2)+.18*noise(t*260,3)
    rr=np.hypot(dx/96,dy/62);top=np.clip((P[...,2]-1150)/45,0,1);jag=.07*(noise(t*420,5)-.5)*2
    te=np.clip((.66+jag-rr)/.10,0,1)*np.clip((P[...,2]-1168)/10,0,1);te=np.maximum(te,np.clip((1052+14*(noise(dx*.5,7)-.5)-P[...,2])/22,0,1)*(np.abs(dx)<32))
    b=cv2.GaussianBlur(np.where(bd,.7,S),(0,0),1.5);D=np.clip(b*1.08-.03,0,1);R=grad(np.clip(D*(.80+.36*st)+.02,0,1),RED);Tn=grad(np.clip(D*(.95+.10*st)+.04,0,1),TEN)
    k=te[...,None]*.88;im=R*(1-k)+Tn*k
    zf=np.where(bd,Zd[~bd].max()+60,Zd).astype(np.float32);e=(np.abs(cv2.Laplacian(zf,cv2.CV_32F,ksize=1))>max(1.6,7*px)).astype(np.uint8)*255;e=cv2.GaussianBlur(cv2.dilate(e,np.ones((3,3),np.uint8)),(3,3),0)/255.
    im=im*(1-.75*e[...,None])+np.array((30,16,60))*.75*e[...,None];ad=np.maximum((~bd).astype(np.float32),e*(~bd))
    a=bo[...,3]/255.;C=bo[...,:3];lum=C.mean(2)/255.;C=C*.72+255*.28*np.array((1,.985,.965))
    fr=(~bb)&(~bd)&(Zb<Zd-6)                       # 가로막 앞에 있는 뼈
    fr=cv2.GaussianBlur(fr.astype(np.float32),(0,0),1);edge=np.clip((.62-lum)/.4,0,1)
    ab=a*(.42+.38*edge)                           # 몸에서 비치는 뼈
    # 뒤쪽 뼈, 가로막, 앞쪽 뼈 순서로 겹침
    A1=ab;I1=C;A2=ad+A1*(1-ad);I2=(im*ad[...,None]+I1*(A1*(1-ad))[...,None])/np.maximum(A2,1e-3)[...,None]
    af=a*fr*(al+.35*edge);A3=af+A2*(1-af);I3=(C*af[...,None]+I2*(A2*(1-af))[...,None])/np.maximum(A3,1e-3)[...,None]
    pm=cv2.resize((I3*A3[...,None]).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA);A=cv2.resize(A3.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)
    return np.dstack([np.clip(pm/np.maximum(A[...,None],1e-3),0,255),A*255]).astype(np.uint8)
if __name__=='__main__':
    L=[]
    for i,(az,el) in enumerate(((20,16),)):
        im=make(az,el,380,(0,-110,1125));cv2.imwrite(f'/tmp/b3/dia{i}.png',im);L.append(over(im,(255,255,255)))
    cv2.imwrite('/tmp/b3/dia_s.png',np.hstack(L))
    import io,json,base64;from PIL import Image
    im=Image.fromarray(over(im,(255,255,255))[...,::-1]);o={}
    for t,f,q in(('hi','WEBP',88),('lo','AVIF',50)):b=io.BytesIO();im.save(b,f,quality=q,**({'method':6} if t=='hi' else {'speed':4}));o[t]=base64.b64encode(b.getvalue()).decode();print(t,len(o[t]))
    json.dump(o,open('/tmp/w/dia.json','w'))
