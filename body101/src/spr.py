# 그림 조각을 앱에 넣을 작은 PNG와 SVG로 바꿈
import sys,io,base64,json
sys.path.insert(0,'/tmp/w/d6')
from g4 import *
def uri(im):
    b=io.BytesIO();im=im.convert('RGBA');n=len(im.getcolors(9999));q=im.quantize(min(n,250),method=Image.Quantize.FASTOCTREE) if n<250 else im
    if q.convert('RGBA').tobytes()!=im.tobytes():q=im
    q.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def svg(im):
    p=im.load();C={}
    for y in range(im.height):
        x=0
        while x<im.width:
            c=p[x,y];x0=x
            while x<im.width and p[x,y]==c:x+=1
            if c[3]:C.setdefault('#%02X%02X%02X'%c[:3],[]).append(f'M{x0} {y}h{x-x0}v1h-{x-x0}z')
    return f'<svg viewBox="0 0 {im.width} {im.height}" shape-rendering="crispEdges">'+''.join(f'<path fill="{k}" d="{"".join(v)}"/>' for k,v in C.items())+'</svg>'
import g4
sk=sky([hx(c) for c in NS]).crop((0,0,4,H))
def hl():
    im=Image.new('RGB',(W,70),(255,0,255));hills(im,46,'#4a4bb0','#8f8be8',5,30);hills(im,62,'#343a94','#6a6fd0',8,20)
    im=im.convert('RGBA');p=im.load()
    for y in range(70):
        for x in range(W):
            if p[x,y][:3]==(255,0,255):p[x,y]=(0,0,0,0)
    return im
st=Image.new('RGBA',(W,260));q=st.load();r=random.Random(3)
for _ in range(46):
    x,y=r.randrange(3,W-3),r.randrange(4,256);q[x,y]=hx(r.choice(['#8f9be8','#cbe1f8']))+(255,)
    if r.random()<.15:
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):q[x+a,y+b]=hx('#8f9be8')+(255,)
h=hero2()
face=h.crop((6,1,38,28)) # 얼굴만
sad=h.copy();d=ImageDraw.Draw(sad);d.rectangle((13,18,14,21),fill=hx('#7fd8e8')+(255,));d.rectangle((29,18,30,20),fill=hx('#7fd8e8')+(255,))
starp=lambda a,b:outline(spr(["....aa....","....aa....","...aaaa...","aaaaaaaaaa",".bbbbbbbb.","..bbbbbb..","..bbbbbb..",".bbb..bbb.",".bb....bb."],dict(a=hx(a),b=hx(b))),hx('#0e1030'))
ht=lambda c,c2,w:svg(outline(spr([".aa.aa.","awaaaaa","aaaaaaa",".bbbbb.","..bbb..","...b..."],dict(a=hx(c),b=hx(c2),w=hx(w))),hx('#0e1030')))
# 뼈돌이 조금 작게: 얼굴 점은 그대로 두고 빈 줄만 빼기 + 윤곽선 두 겹
def cut(im,X,Y):
    xs=[x for x in range(im.width) if x not in X];ys=[y for y in range(im.height) if y not in Y];o=Image.new('RGBA',(len(xs),len(ys)))
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):o.putpixel((i,j),im.getpixel((x,y)))
    return o
INK=hx('#070818')
def bold(im):
    im=im.copy();p=im.load();e=hx('#0e1030')
    for y in range(im.height):
        for x in range(im.width):
            if p[x,y]==e+(255,):p[x,y]=INK+(255,)
    return outline(im,INK)
CX,CY=(6,11,12,33),(5,7,19,31,37)
face=bold(face);h=bold(cut(h,CX,CY));sad=bold(cut(sad,CX,CY));print(h.size,face.size)
O_=dict(sky=uri(sk),hills=uri(hl()),stars=uri(st),moon=uri(moon()),isl=uri(island(72,1,2)),isd=uri(island(72,0,4)),hero=svg(h),sad=svg(sad),
 star=[svg(starp('#4a55a8','#3b4499')),svg(starp('#ffe98a','#ff9f43'))],heart=[ht('#3b4499','#30387a','#4a55a8'),ht('#ff5d63','#d8384c','#ffffff')])
O_['face']=svg(outline(face)) if 0 else svg(face)
json.dump(O_,open('/tmp/w/night.json','w'));print({k:len(str(v)) for k,v in O_.items()})
# 연습 메뉴 픽셀 그림
def fig(up):
    im=Image.new('RGBA',(40,44));P_=lambda fn,c:im.paste(Image.new('RGBA',im.size,hx(c)+(255,)),(0,0),ss(40,44,fn))
    body=lambda d,k:(E(d,k,11,2,21,12),d.rounded_rectangle((11*k,13*k,21*k,31*k),4*k,fill=255),d.rounded_rectangle((12*k,28*k,16*k,44*k),2*k,fill=255),d.rounded_rectangle((17*k,28*k,21*k,44*k),2*k,fill=255))
    P_(body,'#8E9AC8');P_(lambda d,k:(E(d,k,11,2,18,9),d.rounded_rectangle((12*k,14*k,16*k,29*k),2*k,fill=255)),'#B9C4E6')
    a=(16,16,17,25);b=(17,25,29,17) if up else (17,25,30,27)
    P_(lambda d,k:[d.line([v*k for v in q],fill=255,width=5*k) for q in(a,b)]+[E(d,k,b[2]-3,b[3]-3,b[2]+3,b[3]+3)],'#2F8DF0')
    P_(lambda d,k:[d.line([v*k for v in (q[0]-1,q[1]-1,q[2]-1,q[3]-1)],fill=255,width=2*k) for q in(b,)],'#8CC8FF')
    return outline(im,hx('#0e1030'))
two=Image.new('RGBA',(84,46));two.paste(fig(0),(0,0));two.paste(fig(1),(42,0))
def q8(im,n):
    a=im.split()[3];r=im.convert('RGB').quantize(n,dither=Image.Dither.NONE).convert('RGBA');r.putalpha(a);return r
hd=pixbone('hand',96,20);hd=hd.crop((0,hd.height-74,hd.width,hd.height-22)) if 0 else pixbone('hand',84,18)
dl=pixbone('delt',76,18)
print(hd.size,dl.size)
O_.update(p1=uri(q8(hd,24)),p2=uri(q8(dl,24)),p3=uri(two),p4=uri(moon(.42)));json.dump(O_,open('/tmp/w/night.json','w'));print({k:len(O_[k]) for k in('p1','p2','p3','p4')})
s=Image.new('RGBA',(300,90),hx('#c8dafc')+(255,));[P(s,i,x,2) for i,x in((hd,5),(dl,80),(two,180))];up(s).save('/tmp/w/p.png')
# 뼈돌이: 한 점 한 점 찍은 굵은 픽셀 (화면에서 한 점 = 3px)
BD=["..........WWWWWWWW.....","........WWWWWWWWWWWl...",".......WWWWWWWWWWWWWl..",".......WWWWWWWWWWWWWl..",".......WWKKKWWWKKKWWl..",".......WKKKKKWKKKKKWl..",".......WKwwKKWKwwKKWl..",".......WKwKKKWKwKKKWl..",".......WWKKKWKWKKKWll..","........WWWWWWWWWWll...",".........WKWKWKWKWl....",".........WWWWWWWWll..WW","..rrrrrsssssssssss..WWl",".rrrrrrRWWWWWWWWl.WWWl.","..rrrrrR.WggggWlWWWl...",".rrrrrrRWWWWWWWWl......","rrrrrrR..WggggWl.......",".rrrrR..WWWWWWWWl......","..rR...WWWl..WWWl......","......WWWl.....WWWl....",".....WWl.........WWl...","................WWl...."]
BP={k:hx(v) for k,v in dict(W='#ffffff',l='#b4c3f5',K='#15173d',w='#ffffff',r='#f04a58',R='#b52a48',s='#ff7a7a',g='#98a4ec').items()}
im0=spr(BD,BP);nh=outline(im0,hx('#0e1030'))
s0=im0.copy();[s0.putpixel(q,hx('#7fd8e8')+(255,)) for q in((9,9),(9,10),(9,11),(17,9),(17,10))];ns=outline(s0,hx('#0e1030'))
fc=outline(spr(BD[:12],BP).crop((7,0,21,12)),hx('#0e1030'))
# (못생겼다고 해서 쓰지 않음) json.dump(O_,open('/tmp/w/night.json','w'));print(nh.size,fc.size,len(O_['hero']))
nh.resize((nh.width*12,nh.height*12),0).save('/tmp/w/p.png')
# 지금 깰 블록을 가리키는 화살표
AR=["...WWww...","...WWww...","...WWww...","...WWww...","WWWWWwwwww",".WWWWwwww.","..WWWwww..","...WWww...","....Ww...."]
ar=outline(spr(AR,{'W':hx('#ffffff'),'w':hx('#7CCBFF')}),hx('#0e1030'));O_.update(arw=svg(ar));json.dump(O_,open('/tmp/w/night.json','w'));print(ar.size)
