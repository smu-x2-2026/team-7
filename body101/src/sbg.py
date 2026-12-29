# 정답 베기 배경: 4px 픽셀 밤하늘(남색 띠, 디더, 별, 구름, 언덕). slbg.txt로 저장
import random,math,io,base64
from PIL import Image
random.seed(11);W,H=120,200
C=[(12,16,58),(17,23,78),(23,32,99),(30,43,120),(38,55,140),(47,69,160)]
im=Image.new('RGB',(W,H));p=im.load();B=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
E=[0,70,105,132,154,172]
for y in range(H):
    k=max(i for i in range(6) if y>=E[i]);nx=E[k+1] if k<5 else 999;f=max(0,(y-(nx-9))/9)
    for x in range(W):
        p[x,y]=C[min(5,k+(1 if f>0 and B[y%4][x%4]/16<f else 0))]
for _ in range(46):
    x,y=random.randrange(2,W-2),random.randrange(3,150);p[x,y]=random.choice([(143,166,240),(199,214,255),(98,122,206)])
for x,y in[(14,118),(103,126),(60,136),(30,142),(92,108),(108,24),(9,40)]:
    for dx,dy in((0,0),(1,0),(-1,0),(0,1),(0,-1)):p[x+dx,y+dy]=(255,255,255) if (dx,dy)==(0,0) else (143,166,240)
def cloud(cx,cy,s,c,h):
    for y in range(-9,1):
        for x in range(-22,23):
            if any((x-a*s)**2/(r*s*1.25)**2+(y+b*s)**2/(r*s)**2<1 for a,b,r in((-10,1,5),(-3,4,6.5),(5,3,6),(12,0,4.5))) and 0<=cx+x<W:
                t=any((x-a*s)**2/(r*s*1.25)**2+(y-1+b*s)**2/(r*s)**2<1 for a,b,r in()) 
                p[cx+x,cy+y]=c
    for x in range(-22,23):
        if 0<=cx+x<W:
            for y in range(-10,1):
                if p[cx+x,cy+y]==c:p[cx+x,cy+y]=h;break
cloud(22,158,.85,(52,76,170),(96,124,214));cloud(96,170,1,(52,76,170),(96,124,214))
for x in range(W):
    a=int(180-5*math.sin(x/15+1)-3*math.sin(x/6.5));b=int(189-4*math.sin(x/11+4)-2*math.sin(x/5))
    for y in range(a,H):p[x,y]=(74,103,196) if y==a else (28,42,116) if (x+y)%7 or y>a+7 else (36,53,136)
    for y in range(b,H):p[x,y]=(52,74,160) if y==b else (15,22,74)
im=im.quantize(24);f=io.BytesIO();im.save(f,'PNG',optimize=True);open('/tmp/w/slbg.txt','w').write('data:image/png;base64,'+base64.b64encode(f.getvalue()).decode());print(len(f.getvalue()))
