import sys;sys.path.insert(0,'/tmp/b3')
import dia
from dia import *
import io,json,base64;from PIL import Image
# 겹친 종아리 근육: 보여 줄 근육은 진하게, 나머지 하나는 비치게. 모양은 BodyParts3D
def load(n,k):
    r=vtk.vtkSTLReader();r.SetFileName(B+'stl/'+F[n]);r.Update();c=vtk.vtkCleanPolyData();c.SetInputData(r.GetOutput());c.Update()
    s=vtk.vtkWindowedSincPolyDataFilter();s.SetInputData(c.GetOutput());s.SetNumberOfIterations(30);s.SetPassBand(.05);s.NonManifoldSmoothingOn();s.NormalizeCoordinatesOn();s.Update()
    m=vtk.vtkPolyDataNormals();m.SetInputData(s.GetOutput());m.SplittingOff();m.AutoOrientNormalsOn();m.ConsistencyOn();m.Update();SM[k]=m.GetOutput();q=pts(k);print(k,q.min(0),q.max(0))
load('right soleus','so');load('medial head of right gastrocnemius','gm');load('lateral head of right gastrocnemius','gl');load('right calcaneal tendon','te')
def part(win,v,k,px,tz):
    S=win.shot([act(k,(1,1,1),1)],v)[0][:,:,0].astype(np.float32)/255;Z,bg=win.shot([act(k,(1,1,1),0)],v,True)[1];h_,w_=Z.shape;on=~bg
    xx=np.arange(w_)[None]*np.ones((h_,1));any_=on.any(1);l=np.where(any_,on.argmax(1),0).astype(np.float32);r_=np.where(any_,w_-1-on[:,::-1].argmax(1),1).astype(np.float32)
    ys=np.where(any_)[0];l[ys]=cv2.GaussianBlur(l[ys][:,None],(1,0) if 0 else (0,0),9)[:,0];r_[ys]=cv2.GaussianBlur(r_[ys][:,None],(0,0),9)[:,0]
    t=np.clip((xx-l[:,None])/np.maximum(r_-l,8)[:,None],-.1,1.1);yy=np.arange(h_)[:,None]*np.ones((1,w_));H=max(1,len(ys));y0=ys[0];vv=(yy-y0)/H
    sl={'so':-.35*(t-.5),'gm':.22,'gl':-.22,'te':0}[k];f=t+sl*vv
    st=.5*noise((f+2)*46+noise(vv*9,11)*.4,1)+.32*noise((f+2)*110,2)+.18*noise((f+2)*17,3)
    D=np.clip(cv2.GaussianBlur(np.where(bg,.7,S),(0,0),1.5)*1.08-.03,0,1);m=grad(np.clip(D*(.80+.36*st)+.02,0,1),RED);T=grad(np.clip(D*(.93+.12*st)+.04,0,1),TEN)
    jag=.05*(noise((f+2)*60,5)-.5)
    if k=='te':w=np.ones_like(vv)
    else:
        a,b=tz;w=np.clip((a+jag-vv)/.06,0,1)+np.clip((vv-b-jag)/.05,0,1)
    w=np.clip(w,0,1)[...,None]*.9;im=m*(1-w)+T*w
    zf=np.where(bg,Z[on].max()+40,Z).astype(np.float32);e=(np.abs(cv2.Laplacian(zf,cv2.CV_32F,ksize=1))>max(1.6,7*px)).astype(np.uint8)*255;e=cv2.GaussianBlur(cv2.dilate(e,np.ones((3,3),np.uint8)),(3,3),0)/255.*on
    im=im*(1-.7*e[...,None])+np.array((30,20,70))*.7*e[...,None];return im,np.where(bg,1e9,Z),cv2.GaussianBlur(on.astype(np.float32),(3,3),0)*on,e
TZ=dict(so=(.03,.93),gm=(.07,.96),gl=(.07,.96),te=None)
def merge(L):
    Z=np.min([l[1] for l in L],0);im=np.zeros_like(L[0][0]);a=np.zeros_like(Z);e=np.zeros_like(Z)
    for i,z,al,ed in L:
        k=(z<=Z)&(z<1e8);im[k]=i[k];a[k]=al[k];e[k]=ed[k]
    return im,Z,a,e
def calf(hot,az,el=2,W=720,H=900,ss=2,h=470,cen=(-85,0,250)):
    v=cam(cen,az,h,el);N_=sorted({'right femur','right tibia','right fibula','right patella'}|RS['foot']);w_,h_=W*ss,H*ss;win=Win(w_,h_);px=2*v[2]/h_
    bo=draw(N_,set(),v,w_,h_,None,ss=1,lw=3).astype(np.float32);Zb,bb=win.shot([act(b,(1,1,1),0) for b in N_],v,True)[1];Zb=np.where(bb,1e9,Zb)
    P={k:part(win,v,k,px,TZ[k]) for k in('so','gm','gl','te')}
    A,Bk=(['so','te'],['gm','gl']) if hot=='so' else (['gm','gl','te'],['so'])
    h1=merge([P[k] for k in A]);g=merge([P[k] for k in Bk])
    col=bo[...,:3].copy();al=bo[...,3]/255.
    def over_(i,a):
        nonlocal col,al
        n=a+al*(1-a);col=(i*a[...,None]+col*(al*(1-a))[...,None])/np.maximum(n,1e-3)[...,None];al=n
    gi=g[0]*.6+np.array((200,208,236))*.4     # 비치는 근육은 옅게
    def ghost():
        vis=(g[1]<Zb)&(g[1]<1e8);over_(gi,g[2]*vis*(.55+.45*g[3]))
    if hot!='so':ghost()
    vis=(h1[1]<Zb+1);over_(h1[0],h1[2]*vis)
    if hot=='so':
        vis=(g[1]<np.minimum(Zb,h1[1]));on=(h1[1]<Zb+1);over_(gi,g[2]*vis*(np.where(on,.20,.46)+.5*g[3]))
    pm=cv2.resize((col*al[...,None]).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA);Al=cv2.resize(al.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)
    return np.dstack([np.clip(pm/np.maximum(Al[...,None],1e-3),0,255),Al*255]).astype(np.uint8)
if __name__=='__main__':
    o={};L=[]
    for k,n in(('so','soleus'),('gm','gastroc')):
        a=over(calf(k,150,h=520,cen=(-85,0,238)),(255,255,255));L.append(a);im=Image.fromarray(a[...,::-1]);o[n]={}
        for t,f,q in(('hi','WEBP',88),('lo','AVIF',46)):b=io.BytesIO();im.save(b,f,quality=q,**({'method':6} if t=='hi' else {'speed':4}));o[n][t]=base64.b64encode(b.getvalue()).decode()
        print(n,[len(x) for x in o[n].values()])
    json.dump(o,open('/tmp/w/calf.json','w'));cv2.imwrite('/tmp/b3/calf_s.png',np.hstack(L))
