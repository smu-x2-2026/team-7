# 펫 4마리: 구역을 하나 깰 때마다 한 마리 (뼈돌이와 같은 그림체: 큰 머리, 큰 눈, 두 겹 윤곽선)
exec(open('/tmp/w/d6/spr.py').read().split('O_=dict(sky=')[0])
def mk(w,h):
    im=Image.new('RGBA',(w,h));return im,(lambda fn,c:im.paste(Image.new('RGBA',(w,h),hx(c)+(255,)),(0,0),ss(w,h,fn)))
def shade(im,m,n):
    """오른쪽과 아래 가장자리만 한 톤 어둡게"""
    p=im.load();a=hx(m)+(255,);b=hx(n)+(255,);T=[]
    g=lambda x,y:p[x,y][3] if 0<=x<im.width and 0<=y<im.height else 0
    for y in range(im.height):
        for x in range(im.width):
            if p[x,y]==a and (not g(x+2,y) or not g(x+1,y+1)):T.append((x,y))
    for q in T:p[q]=b
def eyes(im,x1,x2,y,h=4):
    d=ImageDraw.Draw(im)
    for x in(x1,x2):d.rectangle((x,y,x+2,y+h-1),fill=hx('#15173d')+(255,));d.point((x+2,y),fill=(255,255,255,255));d.point((x+2,y+1),fill=(255,255,255,255))
K_=hx('#15173d')+(255,)
def dog():
    im,A=mk(20,19)
    A(lambda d,k:d.line((15*k,15*k,18*k,11*k),fill=255,width=2*k),'#ffffff')
    A(lambda d,k:d.rounded_rectangle((5*k,11*k,15*k,19*k),2*k,fill=255),'#ffffff')
    A(lambda d,k:d.rounded_rectangle((3*k,1*k,17*k,12*k),5*k,fill=255),'#ffffff');shade(im,'#ffffff','#b4c3f5')
    A(lambda d,k:(d.rounded_rectangle((1*k,2*k,5*k,10*k),2*k,fill=255),d.rounded_rectangle((15*k,2*k,19*k,10*k),2*k,fill=255)),'#c98a5a')
    A(lambda d,k:(d.rectangle((4*k,3*k,5*k,9*k),fill=255),d.rectangle((18*k,4*k,19*k,9*k),fill=255)),'#9a6038')
    eyes(im,6,11,4);d=ImageDraw.Draw(im);d.rectangle((9,8,10,8),fill=K_);d.point((8,9),fill=K_);d.point((11,9),fill=K_);d.line((9,10,10,10),fill=hx('#ff7a7a')+(255,))
    d.line((6,12,14,12),fill=hx('#e8394a')+(255,));d.point((10,13),fill=hx('#ffe98a')+(255,));d.line((10,16,10,18),fill=hx('#b4c3f5')+(255,));return im
def bat():
    im,A=mk(28,17)
    for s in(0,1):
        X=lambda v,s=s:(28-v) if s else v
        A(lambda d,k:d.polygon([(X(a)*k,b*k) for a,b in((10,7),(6,2),(0,4),(1,12),(4,10),(6,13),(8,11),(11,13))],fill=255),'#6a55d8')
    A(lambda d,k:(d.polygon([(9*k,5*k),(9*k,0),(13*k,3*k)],fill=255),d.polygon([(19*k,5*k),(19*k,0),(15*k,3*k)],fill=255),E(d,k,8,2,20,15)),'#a994ff');shade(im,'#a994ff','#8571ea')
    eyes(im,10,15,6);d=ImageDraw.Draw(im);d.line((12,11,15,11),fill=K_);d.point((12,12),fill=(255,255,255,255));d.point((15,12),fill=(255,255,255,255));d.point((9,10),fill=hx('#ff9ec4')+(255,));d.point((18,10),fill=hx('#ff9ec4')+(255,));return im
def cat():
    im,A=mk(21,20)
    A(lambda d,k:d.line((15*k,17*k,19*k,16*k,19*k,10*k),fill=255,width=2*k),'#ffb347')
    A(lambda d,k:d.rounded_rectangle((5*k,12*k,15*k,20*k),3*k,fill=255),'#ffb347')
    A(lambda d,k:(d.polygon([(3*k,7*k),(3*k,0),(8*k,3*k)],fill=255),d.polygon([(17*k,7*k),(17*k,0),(12*k,3*k)],fill=255),d.rounded_rectangle((2*k,2*k,18*k,13*k),5*k,fill=255)),'#ffb347');shade(im,'#ffb347','#e88a2c')
    A(lambda d,k:(E(d,k,7,8,13,13),E(d,k,7,14,13,20)),'#fff3d6')
    eyes(im,5,12,5);d=ImageDraw.Draw(im);d.line((9,9,10,9),fill=hx('#ff7a7a')+(255,));d.point((8,10),fill=K_);d.point((11,10),fill=K_);d.line((9,11,10,11),fill=K_)
    for x in(8,10,12):d.line((x-0,2,x-0,3),fill=hx('#c9661c')+(255,))
    return im
def dragon():
    im,A=mk(26,21)
    for s in(0,1):
        X=lambda v,s=s:(24-v) if s else v
        A(lambda d,k:d.polygon([(X(a)*k,b*k) for a,b in((9,15),(1,8),(0,14),(3,14),(4,17),(9,18))],fill=255),'#ffe98a')
    A(lambda d,k:d.line((15*k,19*k,22*k,19*k,24*k,16*k),fill=255,width=2*k),'#7CCBFF')
    A(lambda d,k:d.rounded_rectangle((7*k,12*k,17*k,21*k),3*k,fill=255),'#7CCBFF')
    A(lambda d,k:d.rounded_rectangle((4*k,2*k,20*k,14*k),5*k,fill=255),'#7CCBFF');shade(im,'#7CCBFF','#3E9BF5')
    A(lambda d,k:(d.polygon([(6*k,4*k),(6*k,0),(9*k,3*k)],fill=255),d.polygon([(18*k,4*k),(18*k,0),(15*k,3*k)],fill=255)),'#ffe98a')
    A(lambda d,k:(E(d,k,8,14,16,22),d.rounded_rectangle((7*k,10*k,17*k,14*k),2*k,fill=255)),'#e6f5ff')
    eyes(im,7,14,5);d=ImageDraw.Draw(im);d.point((10,11),fill=hx('#3E9BF5')+(255,));d.point((13,11),fill=hx('#3E9BF5')+(255,));return im
PT=[bold(outline(f(),hx('#0e1030'))) for f in(dog,bat,cat,dragon)]
if __name__=='__main__':
    sh=Image.new('RGB',(1300,420),(51,64,154));x=20
    for q in[h]+PT:b=q.resize((q.width*7,q.height*7),0);sh.paste(b,(x,400-b.height),b);x+=b.width+20
    sh.save('/tmp/w/g.png');O=json.load(open('/tmp/w/night.json'));O['pets']=[svg(q) for q in PT];O['petw']=[q.width for q in PT];json.dump(O,open('/tmp/w/night.json','w'));print([q.size for q in PT])
