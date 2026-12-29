# 멍돌이 간식(뼈 모양 쿠키)과 냥돌이 간식(생선) 픽셀 그림
import json
P={'o':'#C98A54','h':'#EDBE8A','d':'#A0632F','k':'#7A4520',
   'b':'#7FC4F5','l':'#C9EBFF','s':'#4A93DB','w':'#FFFFFF','e':'#1B2060','p':'#FFB3C1'}
BONE='''
..hhh.........hhh..
.hoooo.......hoooo.
.hooooo.....hooood.
.hoooooohhhhoooood.
..oooooooooooooodd.
...ooookooooookoo..
...oooooookoooood..
..hoooooooooooood..
.hoooooddddddooood.
.hoooood.....ooood.
.ooooodd.....ooodd.
..oddd........ddd..
'''
FISH='''
.........sss........
.......sbbbbs.....s.
....lllllllbbs...sb.
..lllllllllbbbs.sbb.
.llllllllbsbbbbsbbb.
.lweellllllsbbbbbbs.
.lweellllbsbbbbbbb..
.lllllllllbsbbbbbbs.
.ppllllllbsbbbbsbbb.
..llwwwwwwbbbbs.sbb.
....wwwwwwbbbs...sb.
.......sbbs.......s.
........ss..........
'''
def svg(t):
    L=t.strip('\n').split('\n');w=max(map(len,L));L=[l.ljust(w,'.') for l in L];H=len(L)+4;W=w+4;g={}
    for y,l in enumerate(L):
        for x,c in enumerate(l):
            if c!='.':g[x+2,y+2]=P[c]
    for r in(1,2): # 다른 펫과 같은 두 겹 윤곽선
        for (x,y) in [k for k in g]:
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                if (x+a,y+b) not in g:g[x+a,y+b]='#070818'
    x0=min(x for x,y in g);x1=max(x for x,y in g);y0=min(y for x,y in g);y1=max(y for x,y in g);c={}
    for y in range(y0,y1+1):
        x=x0
        while x<=x1:
            v=g.get((x,y));n=1
            while v and g.get((x+n,y))==v:n+=1
            if v:c[v]=c.get(v,'')+f'M{x-x0} {y-y0}h{n}v1h-{n}z'
            x+=n
    return f'<svg viewBox="0 0 {x1-x0+1} {y1-y0+1}" shape-rendering="crispEdges">'+''.join(f'<path fill="{k}" d="{d}"/>' for k,d in c.items())+'</svg>',x1-x0+1
d=json.load(open('/tmp/w/night.json'))
if 'pets4' not in d:d['pets4'],d['petw4']=list(d['pets']),list(d['petw'])
for i,t in((1,BONE),(3,FISH)):d['pets'][i],d['petw'][i]=svg(t)
json.dump(d,open('/tmp/w/night.json','w'),ensure_ascii=False)
