# 귓속뼈: Frank Gaillard, Radiopaedia.org rID 35809, CC BY-NC-SA 4.0 (anatomytool.org에서 받은 rp.jpg)를 뼈 셋으로 나눠 칠함 -> /tmp/b3/b_malleus.png 등
import cv2,numpy as np
grad=lambda S,st:np.dstack([np.interp(S,[s[0] for s in st],[s[1][i] for s in st]) for i in(2,1,0)])
BN2=[(0,(104,120,138)),(.22,(140,154,170)),(.45,(186,196,207)),(.68,(219,225,231)),(.86,(235,239,242)),(1,(246,248,249))]
YEL=[(0,(150,98,10)),(.22,(196,136,20)),(.45,(236,180,40)),(.7,(250,208,70)),(.88,(255,224,104)),(1,(255,236,150))]
CAR=[(0,(110,140,170)),(.45,(168,194,218)),(.8,(206,224,240)),(1,(226,238,248))]
a=cv2.imread('rp.jpg');G=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);h,w=G.shape
ln=(G<150).astype(np.uint8);wall=cv2.dilate(ln,np.ones((3,3),np.uint8));F=(wall*255).copy();mk=np.zeros((h+2,w+2),np.uint8);cv2.floodFill(F,mk,(5,5),128)
M=((F!=128)*255).astype(np.uint8);M=cv2.erode(M,np.ones((3,3),np.uint8));M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((9,9),np.uint8));M[1350:,1230:]=0
n,l,s,_=cv2.connectedComponentsWithStats(M);print([(i,*map(int,s[i])) for i in range(1,n)]);M=np.isin(l,[i for i in range(1,n) if s[i,4]>9000]).astype(np.uint8)
P1=np.array([(905,315),(938,345),(975,392),(1003,440),(1016,480),(1018,540),(1024,600),(1015,655),(995,700),(966,740),(925,752)],np.int32)
P2=np.array([(625,1128),(600,1141),(560,1138),(538,1155),(526,1190),(526,1220),(538,1248),(565,1272),(580,1290)],np.int32)
cut=M.copy();cv2.polylines(cut,[P1,P2],False,0,3);n,l,s,c=cv2.connectedComponentsWithStats(cut,connectivity=4);k=sorted([i for i in range(1,n) if s[i,4]>6000],key=lambda i:-c[i][0]);print([(i,int(s[i,4]),c[i].round()) for i in k])
own=np.full((h,w),-1);D=[cv2.distanceTransform((l!=i).astype(np.uint8),cv2.DIST_L2,5) for i in k];grp=[0 if c[i][0]>1000 else 1 if (c[i][0]>560) else 2 for i in k];q=np.argmin(D,0);own=np.array(grp)[q];own[M==0]=-1
L=cv2.inpaint(G,cv2.dilate(ln,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA);L=cv2.GaussianBlur(L,(0,0),7).astype(np.float32)/255;S=np.clip((L-.80)/.2,0,1)*.55+.36
d=cv2.distanceTransform(M,cv2.DIST_L2,5);S=np.clip(S-.3*np.exp(-d/14),0,1);I=np.clip((205-G.astype(np.float32))/150,0,1)*(M>0)
B=np.zeros((h,w),np.uint8);B[:,1:]|=((own[:,1:]!=own[:,:-1])*255).astype(np.uint8);B[1:]|=((own[1:]!=own[:-1])*255).astype(np.uint8);E=np.maximum(cv2.GaussianBlur(cv2.dilate(B,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))),(5,5),0)/255.,I*.9)
x0,y0,x1,y1=155,250,1490,1475;m=M>0
for j,nm in enumerate(('malleus','incus','stapes','ossall')):
    H=own==j if j<3 else m;near=cv2.dilate(H.astype(np.uint8),np.ones((9,9)))>0
    im=np.where(H[...,None],grad(S,YEL),grad(S,BN2));ink=np.where(near[...,None],np.array((10,40,70)),np.array((88,58,36)));im=np.where(m[...,None],im,ink);e=(E*.86)[...,None];im=im*(1-e)+ink*e;al=np.maximum(m,E)[...,None]
    o=np.dstack([im*al,al*255]).astype(np.float32)[y0:y1,x0:x1];t=456/o.shape[1];o=cv2.resize(o,(456,round(o.shape[0]*t)),interpolation=cv2.INTER_AREA);A=o[...,3:]/255;O=np.zeros((520,480,4),np.uint8);y=(520-o.shape[0])//2
    O[y:y+o.shape[0],12:468]=np.dstack([np.clip(o[...,:3]/np.maximum(A,1e-3),0,255),o[...,3]]);cv2.imwrite(f'b_{nm}.png',O)
v=[cv2.imread(f'b_{n}.png',-1).astype(float) for n in('malleus','incus','stapes')]
cv2.imwrite('v.png',np.hstack([i[...,:3]*(i[...,3:]/255)+np.array((255,232,222))*(1-i[...,3:]/255) for i in v]).astype(np.uint8))
import io,base64,json
from PIL import Image
o={}
for t,q,z in(('hi',75,1),('lo',40,.8)):
    o[t]={}
    for n in('malleus','incus','stapes','ossall'):
        i=Image.open(f'b_{n}.png').convert('RGBA');i=i.resize((round(480*z),round(520*z)),Image.LANCZOS);b=io.BytesIO()
        i.save(b,'WEBP',quality=q,method=6) if t=='hi' else i.save(b,'AVIF',quality=q,speed=4);o[t][n]=base64.b64encode(b.getvalue()).decode()
json.dump(o,open('/tmp/w/oss.json','w'));print({t:sum(map(len,v.values())) for t,v in o.items()})
