# 옷장 그림: 뼈돌이, 멍돌이, 냥돌이 옷과 모자를 wear.json으로 (build.py가 읽음)
import json,re
N=json.load(open('/tmp/w/night.json'));K='#070818'
def grid(s):
    G={}
    for f,d in re.findall(r'<path fill="([^"]+)" d="([^"]+)"',s):
        for x,y,w,h in re.findall(r'M(-?\d+) (-?\d+)h(\d+)v(\d+)',d):
            for i in range(int(w)):
                for j in range(int(h)):G[int(x)+i,int(y)+j]=f
    return G
def svg(P):
    o={}
    for y in sorted({b for a,b in P}):
        xs=sorted(a for a,b in P if b==y);i=0
        while i<len(xs):
            j=i
            while j+1<len(xs) and xs[j+1]==xs[j]+1 and P[xs[j+1],y]==P[xs[i],y]:j+=1
            o.setdefault(P[xs[i],y],[]).append(f'M{xs[i]} {y}h{j-i+1}v1h-{j-i+1}z');i=j+1
    return ''.join(f'<path fill="{c}" d="{"".join(d)}"/>' for c,d in o.items())
def hat(rows,sh=None,xtra={}):  # rows: y -> (x0,x1,색), 오른쪽 끝은 그늘색
    P={}
    for y,x0,x1,c,*s in rows:
        for x in range(x0,x1+1):P[x,y]=c
        if s:
            for x in range(x1-s[1]+1,x1+1):P[x,y]=s[0]
    P.update(xtra);O={}
    for (x,y) in P:
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            if (x+a,y+b) not in P:O[x+a,y+b]=K
    return {**O,**P}
H,D,C=grid(N['hero']),grid(N['pets'][0]),grid(N['pets'][2]);W=[]
def add(who,slot,n,p,P=None,sw=None):W.append(dict(w=who,s=slot,n=n,p=p,g=svg(P) if P else '',c=sw or 0))
B,b='#4F8DF7','#2F63C9'
# 뼈돌이 모자
add(0,'h','야구 모자',60,hat([(-4,16,23,B,b,2),(-3,14,25,B,b,3),(-2,13,26,B,b,3),(-1,12,27,B,b,4),(0,12,27,B,b,4),(1,11,28,B,b,4),(2,11,28,B,b,4),(3,11,34,b),(4,18,35,b)],xtra={(x,y):'#FFFFFF' for x,y in[(18,-1),(19,-2),(20,-2),(21,-1),(18,0),(21,0),(19,1),(20,1)]}))
R,r_='#E8394A','#B4283A'
add(0,'h','산타 모자',100,hat([(-6,21,29,R,r_,3),(-5,19,30,R,r_,3),(-4,17,30,R,r_,3),(-3,16,28,R,r_,3),(-2,15,28,R,r_,3),(-1,14,27,R,r_,4),(0,13,27,R,r_,4),(1,12,28,R,r_,4),(2,10,29,'#FFFFFF','#C9D5FA',4),(3,10,29,'#FFFFFF','#C9D5FA',4),(4,10,29,'#FFFFFF','#C9D5FA',5)],xtra={(x,y):'#C9D5FA' if x>32 or y>-1 else '#FFFFFF' for x in range(30,35) for y in range(-4,1) if (x,y) not in((30,-4),(34,-4),(30,0),(34,0))}))
G_,g_='#4A55B8','#343D93'
add(0,'h','학사모',150,hat([(-6,17,22,'#6D79DB'),(-5,12,27,'#6D79DB'),(-4,7,32,'#6D79DB'),(-3,12,27,'#6D79DB'),(-2,17,22,'#6D79DB'),(-1,13,26,G_,g_,4),(0,12,27,G_,g_,4),(1,12,27,G_,g_,4),(2,11,28,G_,g_,4),(3,11,28,G_,g_,4)],xtra={**{(x,-4):'#FFE98A' for x in range(20,32)},**{(31,y):'#FFE98A' for y in range(-4,4)},**{(x,y):'#FFB347' for x in(30,31,32) for y in(3,4,5)}}))
Y,y_='#FFD24A','#E09A2B'
def crown(x0,x1,t,b_,pk,gem):
    P={(x,y):y_ if x>x1-3 else Y for x in range(x0,x1+1) for y in range(b_-3,b_+1)}
    for c in pk:
        for k in range(t,b_-2):
            q=(k-t)//2 if t<b_-5 else k-t
            for x in range(c-q,c+q+1):P[x,k]=y_ if x>x1-3 else Y
    P.update(gem);return hat([],xtra=P)
add(0,'h','왕관',300,crown(11,28,-4,4,(12,19,20,27),{(19,2):R,(20,2):R,(19,3):R,(20,3):R,(14,2):B,(14,3):B,(25,2):B,(25,3):B}))
# 뼈돌이 옷: 망토 색 바꾸기와 수술복
add(0,'c','파란 망토',60,sw=['#3E7BEA','#6CA6FF']);add(0,'c','보라 망토',60,sw=['#7D55E0','#A98BFF'])
cp=[p for p,c in H.items() if c=='#E8394A']
fur={(x,y):'#FFFFFF' for x,y in cp if any(H.get((x+d,y+e),K)==K for d,e in((-1,0),(0,1)))}  # 왕 망토: 흰 털 테두리
fur.update({p:'#FFD24A' if p[0]<23 else '#E09A2B' for p,c in H.items() if c=='#FF5A5F'})
for q in((19,24),(20,24),(19,25),(20,25)):fur[q]='#4F8DF7'
add(0,'c','왕 망토',120,fur,['#C22B45','#FF5A5F'])
st={(5,24):'#FFE98A',(9,26):'#FFE98A',(8,29):'#FFE98A',(11,30):'#FFFFFF',(6,32):'#FFFFFF',(11,24):'#FFFFFF',(10,33):'#FFE98A'}
add(0,'c','별밤 망토',200,st,['#2B3490','#4A55B8'])
# 멍돌이
def body(Q,x0,x1,y0,y1,f):return {(x,y):f(x,y,c in('#B4C3F5','#E88A2C')) for (x,y),c in Q.items() if x0<=x<=x1 and y0<=y<=y1 and c not in(K,'#15173D')}
T,t_='#5FC9F0','#3694C4'
add(1,'h','털모자',60,hat([(-2,9,14,T,t_,2),(-1,8,15,T,t_,2),(0,7,16,T,t_,3),(1,6,17,T,t_,3),(2,5,18,'#FFFFFF','#C9D5FA',3),(3,5,18,'#FFFFFF','#C9D5FA',3)],xtra={(x,y):'#C9D5FA' if x>12 else '#FFFFFF' for x in range(10,14) for y in(-5,-4,-3)}))
def cone(cx,t,c1,c2,bot):
    P={}
    for y in range(t,bot+1):
        q=(y-t)//2
        for x in range(cx-q,cx+q+2):P[x,y]=c2 if (x+y)%6<2 else c1
    for x in(cx,cx+1):
        for y in(t-2,t-1):P[x,y]='#FFE98A'
    return hat([],xtra=P)
add(1,'h','고깔모자',60,cone(11,-6,'#FF8FB1','#FFFFFF',3))
add(1,'c','줄무늬 티',80,body(D,7,16,14,20,lambda x,y,s:(('#3E7BEA','#2F63C9') if y%2 else ('#FFFFFF','#C9D5FA'))[s]))
add(1,'c','꿀벌 옷',120,body(D,7,16,14,20,lambda x,y,s:'#2A2350' if y in(16,17,20) else ('#FFD24A','#E09A2B')[s]))
# 냥돌이
bow={(x,y):P for P,L in(('#FF8FB1',[(x,y) for x in(14,15,16) for y in range(1,6)]+[(x,y) for x in(20,21,22) for y in range(1,6)]+[(x,y) for x in(17,19) for y in(2,3,4)]),('#D85C86',[(18,2),(18,3),(18,4),(16,5),(22,5),(22,4),(22,1)])) for x,y in L}
add(2,'h','리본',60,hat([],xtra={(x+1,y-2):c for (x,y),c in bow.items()}))
add(2,'h','작은 왕관',150,crown(7,16,-3,3,(7,11,12,16),{(11,2):R,(12,2):R}))
add(2,'c','분홍 조끼',80,body(C,7,16,15,21,lambda x,y,s:'#FFFFFF' if x==11 else('#FF8FB1','#D85C86')[x>13]))
def sail(x,y,s):
    if y in(15,16) or (y==17 and x in(8,9,14,15)):return '#2F63C9' if not(y==16 and x in(9,14)) else '#FFFFFF'
    if x in(11,12) and y in(17,18):return R
    return('#FFFFFF','#C9D5FA')[x>13]
add(2,'c','세일러복',120,body(C,7,16,15,21,sail))
# 옷걸이 아이콘
json.dump(W,open('/tmp/w/wear.json','w'),ensure_ascii=False);print(len(W),sum(len(w['g']) for w in W))
if __name__=='__main__':
    B0=[N['hero'],N['pets'][0],N['pets'][2]]
    def dr(i,a):
        s=B0[i]
        for w in a:
            if w['c']:s=s.replace('#E8394A',w['c'][0]).replace('#FF5A5F',w['c'][1])
            s=s.replace('</svg>',w['g']+'</svg>')
        return s.replace('<svg',f'<svg width="{[160,110,115][i]}"')
    o=''.join(f'<div>{dr(w["w"],[w])}<p>{w["n"]}</p></div>' for w in W)
    open('/tmp/w/hold.html','w').write('<style>body{background:#2B3490;color:#fff;margin:40px 10px;display:grid;grid-template-columns:repeat(8,1fr);font:14px sans-serif}div{text-align:center;margin:20px 0;align-self:end}svg{overflow:visible}</style>'+o)
