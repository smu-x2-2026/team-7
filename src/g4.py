from g import *
BLUE=('#ffffff','#a9c8f8','#5b4fc4');GOLD=('#ffe98a','#ff9f43','#c2410c');DIM=('#8790d8','#5a62b4','#2a2f70')
def shine(im,cx,y,parts,sz,st=4,gap=8):
    f=F(sz);dd=ImageDraw.Draw(im);w=[dd.textlength(s,font=f) for s,_ in parts];x=int(cx-(sum(w)+gap*(len(parts)-1))/2)
    X=x
    for ps in(0,1):
        x=X
        for (s,(a,b,c)),ww in zip(parts,w):
            m=Image.new('L',(int(ww)+4,sz+8));ImageDraw.Draw(m).text((0,0),s,font=f,fill=255)
            if ps==0:
                for dy in range(-st,st*2+3,2):
                    for dx in range(-st,st+1,2):im.paste(O,(int(x)+dx,y+dy),m)
            else:
                e=max(2,st)
                for q in range(2,e+1,2):im.paste(hx(c),(int(x),y+q),m)
                g=Image.new('RGB',m.size);gd=ImageDraw.Draw(g)
                for yy in range(m.height):gd.line((0,yy,m.width,yy),fill=hx(a if yy<sz*.5 else b))
                im.paste(g,(int(x),y),m)
            x+=ww+gap
def btn(d,x,y,w,h,pal='b',press=0):
    """로고와 같은 두 톤 광택 버튼"""
    a,b,c,e={'b':('#eaf2ff','#a9c8f8','#5b4fc4','#ffffff'),'g':('#ffe98a','#ffb347','#c2410c','#fffbe0'),'n':('#4c57b4','#3b4499','#20265f','#7f8be0'),'v':('#8f7cf0','#6a57d6','#3a2d92','#c5b9ff')}[pal]
    o='#0e1030'
    d.rectangle((x+4,y,x+w-5,y+h-1),fill=o);d.rectangle((x+2,y+2,x+w-3,y+h-3),fill=o);d.rectangle((x,y+4,x+w-1,y+h-5),fill=o)
    d.rectangle((x+4,y+2,x+w-5,y+h-3),fill=c);d.rectangle((x+2,y+4,x+w-3,y+h-5),fill=c)
    hh=h-10
    d.rectangle((x+4,y+2,x+w-5,y+2+hh),fill=b);d.rectangle((x+2,y+4,x+w-3,y+hh),fill=b)
    d.rectangle((x+4,y+2,x+w-5,y+2+hh//2),fill=a);d.rectangle((x+2,y+4,x+w-3,y+2+hh//2),fill=a)
    d.rectangle((x+6,y+4,x+w-7,y+5),fill=e);d.rectangle((x+w-14,y+8,x+w-11,y+9),fill=e);d.rectangle((x+w-10,y+8,x+w-9,y+11),fill=e)
def ss(w,h,fn,k=8):
    m=Image.new('L',(w*k,h*k));fn(ImageDraw.Draw(m),k);return m.resize((w,h),Image.BOX).point(lambda v:255 if v>127 else 0)
def E(d,k,x0,y0,x1,y1,f=255):d.ellipse((x0*k,y0*k,x1*k,y1*k),fill=f)
def moon(z=.68):
    w=h=int(132*z);im=Image.new('RGBA',(w,h));S=lambda fn:ss(w,h,lambda d,k:fn(d,k*z))
    def head(d,k):
        E(d,k,8,2,124,104);d.rounded_rectangle((36*k,78*k,96*k,126*k),12*k,fill=255)
    m=S(head);C=[hx(c) for c in('#6a6fc7','#919de2','#b9c8f2','#dde7fa')]
    p=im.load();mp=m.load()
    for y in range(h):
        for x in range(w):
            if mp[x,y]:
                t=((x-48*z)**2+(y-36*z)**2)**.5/(27*z)+(B4[y%4][x%4]-8)/26
                p[x,y]=C[max(0,min(3,3-int(max(0,t-.55))))]+(255,)
    def holes(d,k):
        E(d,k,26,48,58,80);E(d,k,74,48,106,80);d.polygon([(66*k,76*k),(58*k,91*k),(74*k,91*k)],fill=255)
        for x in(50,64,78):d.rectangle((x*k,104*k,(x+3)*k,126*k),fill=255)
    hm=S(holes);im.paste(Image.new('RGBA',(w,h),hx('#2a2f78')+(255,)),(0,0),Image.composite(hm,Image.new('L',(w,h)),m))
    cr=S(lambda d,k:[E(d,k,a-r,b-r,a+r,b+r) for a,b,r in((40,24,7),(92,28,5),(110,52,4))])
    im.paste(Image.new('RGBA',(w,h),hx('#9fadea')+(255,)),(0,0),cr)
    return im
def island(w,on=1,seed=1):
    r=random.Random(seed);h=30;im=Image.new('RGBA',(w,h));p=im.load()
    top=('#e4fbff','#7fd8e8','#3f9cc4') if on else('#5b66b8','#4a549f','#3b4488')
    rk=('#8a78dc','#6454ba','#43378c') if on else('#3b4488','#30387a','#272d68')
    for x in range(w):
        e=min(x,w-1-x);dp=int(8+min(e,w*.36)*.72+r.choice((-2,0,0,1)))if e>1 else 5
        for y in range(1 if e<2 else 0,min(h,dp)):
            g=5+(1 if(x//3)%2 else 0)+(2 if x%7==0 else 0)
            c=top[0]if y<2 else top[1]if y<g-1 else top[2]if y<g else rk[0]if(y<g+3 or(x+y*2)%13<2)else rk[2]if x>w*.62 or y>dp-4 else rk[1]
            p[x,y]=hx(c)+(255,)
    return outline(im,hx('#0e1030'))
def hero2():
    w,h=40,44;im=Image.new('RGBA',(w,h));A=lambda m,c:im.paste(Image.new('RGBA',(w,h),hx(c)+(255,)),(0,0),m)
    def cape(d,k):d.polygon([(19*k,24*k),(1*k,24*k),(5*k,30*k),(0,35*k),(9*k,37*k),(19*k,31*k)],fill=255)
    A(ss(w,h,cape),'#e8394a')
    def limb(d,k):
        for a in((16,30,12,38),(24,31,32,34),(26,27,34,20),(12,38,8,36),(32,34,33,39)):d.line([v*k for v in a],fill=255,width=3*k)
    A(ss(w,h,limb),'#c9d5fa')
    A(ss(w,h,lambda d,k:d.rounded_rectangle((14*k,25*k,27*k,34*k),3*k,fill=255)),'#ffffff')
    d=ImageDraw.Draw(im);
    for y in(29,32):d.line((16,y,25,y),fill=hx('#98a4ec')+(255,))
    d.rectangle((14,24,27,26),fill=hx('#ff5a5f')+(255,))
    hd=lambda d,k:(E(d,k,7,2,35,22),d.rounded_rectangle((13*k,16*k,30*k,25*k),3*k,fill=255))
    m=ss(w,h,hd);A(m,'#ffffff')
    sh=ss(w,h,lambda d,k:(hd(d,k),E(d,k,2,-3,32,21,0),d.rectangle((13*k,10*k,27*k,23*k),fill=0)));A(sh,'#b4c3f5')
    for a in(13,24):
        d.rectangle((a,9,a+5,15),fill=O+(255,));d.rectangle((a+1,8,a+4,16),fill=O+(255,));d.rectangle((a+3,10,a+4,11),fill=(255,255,255,255))
    d.rectangle((21,16,21,17),fill=O+(255,))
    for a in(17,20,23,26):d.line((a,21,a,23),fill=O+(255,))
    return outline(im,hx('#0e1030'))
NS=['#0f1136','#171b52','#232a75','#33409a','#5057bd','#7f6bd0','#c08ac4','#f3b08e']
def base(seed=3):
    im=sky([hx(c) for c in NS]);stars(im,60,260,seed);return im
def hills(im,y0,c,hi,seed,amp=26,step=3):
    r=random.Random(seed);d=ImageDraw.Draw(im);y=y0
    a=[r.uniform(0,6) for _ in range(3)]
    for x in range(0,W,step):
        y=y0-int(abs(math.sin(x/23+a[0]))*amp+math.sin(x/9+a[1])*amp*.22);y-=y%2
        d.rectangle((x,y,x+step-1,H),fill=hx(c));d.rectangle((x,y,x+step-1,y+1),fill=hx(hi))
def P(im,s,x,y):im.paste(s,(x,y),s)
def spark(d,x,y,c='#ffffff',n=3):
    d.line((x-n,y,x+n,y),fill=c);d.line((x,y-n,x,y+n),fill=c)
def home():
    im=base();d=ImageDraw.Draw(im)
    # 달무리
    for r,c in((58,'#1f2566'),(52,'#2b3384')):
        for y in range(110-r,110+r):
            for x in range(max(0,98-r),min(W,98+r)):
                if (x-98)**2+(y-106)**2<r*r and B4[y%4][x%4]<9:im.putpixel((x,y),hx(c))
    P(im,moon(),54,64)
    hills(im,290,'#4a4bb0','#8f8be8',5,30);hills(im,306,'#343a94','#6a6fd0',8,20)
    S=[(1,50,266),(2,142,242),(3,54,202),(4,146,166)]
    for n,x,y in S:P(im,island(70 if n!=3 else 80,n<4,n),x-(35 if n!=3 else 40),y)
    d=ImageDraw.Draw(im);d.rectangle((0,304,W,H),fill=hx('#141848'))
    d.rectangle((0,304,W,305),fill=hx('#4a53b4'))
    for i in range(1,8):
        t=i/8;x=int(142-62*t);y=int(216-26*t-math.sin(t*math.pi)*38);s=2 if i%2 else 1;d.rectangle((x,y,x+s,y+s),fill=(255,255,255))
    P(im,hero2(),72,150)
    for x,y in((22,40),(176,52),(24,120)):spark(d,x,y)
    b=up(im);d=ImageDraw.Draw(b)
    shine(b,195,34,[('바디',BLUE),('101',GOLD)],64)
    for n,x,y in S:
        k='g' if n==3 else 'b' if n<3 else 'n';w=48;xx=x*2-w//2-(26 if n==3 else 0);yy=y*2-44
        btn(d,xx,yy,w,46,k);T(d,(xx+w//2+1,yy+6),str(n),32 if 1 else 24,'#15173d' if n<4 else '#a9b4f5','ma',None)
        if n<3:
            for i in range(3):star(b,xx-3+i*18,yy-22)
        if n==4:lock(b,xx+54,yy+24)
    shine(b,195,632,[('가슴과 어깨 근육',BLUE)],32,2)
    btn(d,60,684,270,58,'g');T(d,(195,696),'3단계 시작',32,'#5a1d06','ma',None)
    for i,s in enumerate(['단계','도감','연습','서바이벌']):
        T(d,(52+i*96,776),s,16,'#ffd84f' if i==0 else '#a9b4f5','ma',None)
        if i==0:d.rectangle((36,798,67,801),fill='#ffd84f')
    return b
def quiz():
    im=base(9);d=ImageDraw.Draw(im)
    hills(im,300,'#4a4bb0','#8f8be8',12,40);hills(im,330,'#343a94','#6a6fd0',4,24)
    for r,c in((66,'#2f3a90'),(61,'#4552b0'),(55,'#6577cc'),(47,'#8294de')):d.ellipse((97-r,130-r,97+r,130+r),fill=hx(c))
    bn=pixbone('rad',212,24);P(im,bn,(W-bn.width)//2,30)
    P(im,island(64,1,7),4,242);P(im,hero2(),10,200)
    d.rectangle((0,288,W,H),fill=hx('#141848'));d.rectangle((0,288,W,289),fill=hx('#4a53b4'))
    b=up(im);d=ImageDraw.Draw(b)
    d.rectangle((0,0,390,56),fill='#141848');T(d,(20,22),'3/12',16)
    d.rectangle((78,22,288,37),fill='#0e1030');d.rectangle((80,24,286,35),fill='#2a3178');d.rectangle((80,24,140,35),fill='#ff9f43');d.rectangle((80,24,140,29),fill='#ffe98a')
    for i in range(3):heart(b,308+i*22,22)
    shine(b,195,598,[('노란 뼈',GOLD),('의 이름은?',BLUE)],32,2,0)
    for i,s in enumerate(['자뼈','노뼈','위팔뼈','손목뼈']):
        x=22+(i%2)*178;y=660+(i//2)*76;btn(d,x,y,168,60,'g' if i==1 else 'b');T(d,(x+84,y+13),s,32,'#5a1d06' if i==1 else '#1b2060','ma',None)
    return b
def clear():
    im=base(21);d=ImageDraw.Draw(im)
    cx,cy=97,190
    for i in range(16):
        a=i*math.pi/8+.1
        if 1:d.polygon([(cx,cy),(cx+math.cos(a)*330,cy+math.sin(a)*330),(cx+math.cos(a+.2)*330,cy+math.sin(a+.2)*330)],fill=hx('#33409a'))
    stars(im,50,300,5)
    d.rectangle((44,102,151,271),fill=hx('#0e1030'));d.rectangle((42,104,153,269),fill=hx('#0e1030'))
    d.rectangle((45,104,150,268),fill=hx('#ffb347'));d.rectangle((45,104,150,150),fill=hx('#ffe98a'));d.rectangle((45,104,150,105),fill=hx('#fffbe0'))
    d.rectangle((50,109,145,263),fill=hx('#0e1030'))
    for y in range(110,226):d.line((51,y,144,y),fill=hx('#8294de') if y<170 else hx('#6577cc'))
    d.rectangle((51,226,144,262),fill=hx('#1b2060'))
    bn=pixbone('hand',128,24);c=Image.new('RGBA',im.size);c.paste(bn,(97-bn.width//2,102),bn);im.paste(c.crop((51,110,145,226)),(51,110),c.crop((51,110,145,226)))
    for i in range(14):d.line((60+i,110,38+i,110),fill=None) if 0 else None
    for x,y in((34,120),(164,140),(30,236),(168,250),(150,96)):spark(d,x,y,'#fffbe0',4)
    P(im,hero2(),136,238)
    d=ImageDraw.Draw(im);d.rectangle((0,326,W,H),fill=hx('#141848'));d.rectangle((0,326,W,327),fill=hx('#4a53b4'))
    b=up(im);d=ImageDraw.Draw(b)
    shine(b,195,50,[('2단계',BLUE),('클리어!',GOLD)],48,4,12)
    for i in range(3):
        s=outline(spr(["....aa....","....aa....","...aaaa...","aaaaaaaaaa",".bbbbbbbb.","..bbbbbb..","..bbbbbb..",".bbb..bbb.",".bb....bb."],dict(a=hx('#ffe98a'),b=hx('#ff9f43'))),hx('#0e1030')).resize((48,44),Image.NEAREST);b.paste(s,(111+i*60,130),s)
    shine(b,195,462,[('아래팔과 손 뼈',BLUE)],16 if 0 else 24,2) if 0 else T(d,(195,464),'아래팔과 손 뼈',16,'#ffffff','ma',None)
    T(d,(195,490),'도감 No.2',16,'#ffd84f','ma',None)
    T(d,(195,582),'새 도감 카드를 얻었어요!',16,'#ffffff','ma','#0e1030')
    btn(d,60,676,270,58,'g');T(d,(195,688),'다음 단계',32,'#5a1d06','ma',None)
    btn(d,60,748,270,58,'n');T(d,(195,760),'카드 보기',32,'#dfe6ff','ma',None)
    return b
if __name__=='__main__':
    o=Image.new('RGB',(1290,934),(9,10,32))
    for i,f in enumerate((home,quiz,clear)):o.paste(f(),(30+i*420,30))
    ImageDraw.Draw(o).text((30,896),'뼈 그림 자료: BodyParts3D, © The Database Center for Life Science, CC BY 4.0. 픽셀로 바꿔 썼어요.',font=ImageFont.truetype('/tmp/w/d5/GothicA1-Medium.ttf',16),fill='#8f9be8')
    o.save('g4.png')
