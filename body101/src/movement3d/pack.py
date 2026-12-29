import pickle,sys,io,base64,json,numpy as np,cv2,glob,os
from PIL import Image
from multiprocessing import Pool
Q=int(sys.argv[1]);S=float(sys.argv[2]);NO=1
SUB=dict(trl=[0,1,3,4,6,7],trr=[0,2,3,5,6,8],tr=[0,2,3,5,7,9,11],hir=[0,1,3,4,6,8,9,11,12],shr=[0,2,3,5,7,9,10,12,14],scv=[0,1,3,4,5,7],sch=[0,1,3,4,5,7],ne=[0,2,3,5,6,8,9,11,12],scx=[0,1,3,5,7,8],wrd=[0,1,3,5,6,8,9],hia=[0,1,3,5,7,8],pro=[0,1,3,4,6,7,9,10],wr=[0,1,3,4,6,8,9,11,13])
FM=sys.argv[7] if len(sys.argv)>7 else 'webp'
def enc(a,q):
    b=io.BytesIO();
    if FM=='avif':Image.fromarray(a[...,[2,1,0,3]]).save(b,'AVIF',quality=q,speed=4);return b.getvalue()
    Image.fromarray(a[...,[2,1,0,3]]).save(b,'WEBP',quality=q,method=6,alpha_quality=70);return b.getvalue()
def one(p):
    k=os.path.basename(p)[2:-4];base,O=pickle.load(open(p,'rb'))
    f=lambda a:cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_AREA) if S<1 else a
    pm=lambda a:np.dstack([a[...,:3]*(a[...,3:]/255.),a[...,3:]]).astype(np.float32)
    up=lambda a:np.dstack([a[...,:3]/np.maximum(a[...,3:]/255.,1e-3),a[...,3:]]).clip(0,255).astype(np.uint8)
    I=SUB.get(k,list(range(len(O))));base=f(pm(base));fr=[f(pm(O[i])) for i in I];L=[]
    for o in fr:
        d=np.abs(o-base).max(2);m=(d>16).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8));m=cv2.dilate(m,np.ones((3,3),np.uint8));g=up(o);g[m==0]=0;L.append(g)
    A=np.stack(L)[...,3].max(0);ys,xs=np.where(A>8);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;w,h=int(x1-x0),int(y1-y0)
    n=len(L);c=max(1,round((n*h/w)**.5));r=-(-n//c);sh=np.zeros((r*h,c*w,4),np.uint8)
    for i,g in enumerate(L):sh[i//c*h:i//c*h+h,i%c*w:i%c*w+w]=g[y0:y1,x0:x1]
    a,b=(enc(up(base),Q) if base.max()>8 else b''),enc(sh,Q);return k,[int(x0),int(y0),w,h,c,[min(range(n),key=lambda j:abs(I[j]-i)) for i in range(len(O))],base64.b64encode(a).decode(),base64.b64encode(b).decode()]
def bone(k):
    a=cv2.imread(k,-1);w=float(sys.argv[4]);a=cv2.resize(a,None,fx=w,fy=w,interpolation=cv2.INTER_AREA) if w<1 else a;return os.path.basename(k)[2:-4],base64.b64encode(enc(a,int(sys.argv[5]))).decode()
if __name__=='__main__':
    b=dict(Pool(4).map(bone,sorted(glob.glob('/tmp/b3/b_*.png'))));p=enc(cv2.imread('/tmp/b3/plate.png',-1),int(sys.argv[6]));json.dump(dict(b=b,p=base64.b64encode(p).decode()),open(f'/tmp/b3/bn_{sys.argv[3]}.json','w'));print('bones',sum(map(len,b.values())),'plate',len(p)*4//3)
    R=dict(Pool(4).map(one,sorted(glob.glob('/tmp/b3/s_*.pkl')),1));json.dump(dict(W=round(480*S),H=round(520*S),s=R),open(f'/tmp/b3/mv_{sys.argv[3]}.json','w'),separators=(',',':'))
    print(sys.argv,sum(len(v[6])+len(v[7]) for v in R.values()),{k:(len(v[5]),len(v[6])//1000,len(v[7])//1000) for k,v in R.items()})
