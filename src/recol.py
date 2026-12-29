# 원래 근육 그림의 빨강을 채도 낮춘 다홍빛으로. 뼈와 힘줄은 그대로
import json,base64,io,re
import numpy as np,cv2
from PIL import Image
from multiprocessing import Pool
def tone(a):
    rgb=a[...,:3].astype(np.float32);h=cv2.cvtColor(rgb/255,cv2.COLOR_RGB2HSV);H,S,V=h[...,0],h[...,1],h[...,2]
    w=np.clip((S-.22)/.2,0,1)*((H<32)|(H>340));H2=np.where(H>340,H-360,H)
    h[...,0]=(H2+w*4)%360;h[...,1]=S*(1-.20*w);h[...,2]=np.clip(V*(1+.05*w),0,1);o=a.copy();o[...,:3]=np.clip(cv2.cvtColor(h,cv2.COLOR_HSV2RGB)*255+.5,0,255);return o
def f(x):
    b64,fm,q=x;im=Image.open(io.BytesIO(base64.b64decode(b64)));a=tone(np.array(im.convert('RGBA' if 'A' in im.mode else 'RGB')));b=io.BytesIO();Image.fromarray(a).save(b,fm,quality=q,**({'method':5} if fm=='WEBP' else {'speed':4}));return base64.b64encode(b.getvalue()).decode()
def rd(p):return json.loads(open(p,encoding='utf8').read().split('\n')[131].strip().rstrip(';').split('=',1)[1])
if __name__=='__main__':
    P=Pool(4);hi=rd('/mnt/user-data/uploads/a6130512-index.html');lo=json.loads(open('m3_avif.json').read().split('=',1)[1])
    n=json.load(open('dia.json'));cf=json.load(open('calf.json'))
    ks=[k for k in hi['c'] if k in hi['o']]
    R=P.map(f,[(hi['c'][k][2],'WEBP',86) for k in ks]+[(hi['c'][k][2],'AVIF',34) for k in ks]+[(hi['o'][k][4],'WEBP',84) for k in ks]+[(lo['o'][k][4],'AVIF',36) for k in ks],2);m=len(ks)
    for i,k in enumerate(ks):hi['c'][k][2],lo['c'][k][2],hi['o'][k][4],lo['o'][k][4]=R[i],R[m+i],R[2*m+i],R[3*m+i]
    for t,d in(('hi',hi),('lo',lo)):
        d['c']['diaphragm'][2]=n[t]
        for k in cf:d['c'][k][:3]=[720,900,cf[k][t]]
        s=json.dumps(d,separators=(',',':'));open(f'm3_{t}.json','w').write('window.M3='+s);print(t,len(s))
