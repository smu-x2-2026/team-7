# 펫이 입에 문 작은 간식 (펫과 같은 도트 격자)
import json,re
P={'k':'#070818','o':'#C98A54','h':'#EDBE8A','d':'#A0632F','b':'#7FC4F5','l':'#C9EBFF','s':'#4A93DB','e':'#1B2060','w':'#FFFFFF'}
B='''
.kk.......kk.
khhk.....khok
khoohhhhhoook
kooooooooooδk
kodkkkkkkkodk
.kk.......kk.
'''.replace('δ','d')
F='''
...kkkkk...kkk
.kkllllbkkkbsk
klellllbbkbssk
kllllllbbbbsk.
klwwwwbbbkbssk
.kkwwwbbkkkbsk
...kkkkk...kkk
'''
PB={**P,'o':'#E3B071','h':'#FBE0B4','d':'#B9783C'}
def art(t,x0,y0,P=P):
    c={}
    for y,l in enumerate(t.strip('\n').split('\n')):
        for x,ch in enumerate(l):
            if ch!='.':c[ch]=c.get(ch,'')+f'M{x+x0} {y+y0}h1v1h-1z'
    return ''.join(f'<path fill="{P[k]}" d="{d}"/>' for k,d in c.items())
import sys
if __name__=='__main__':
    d=json.load(open('/tmp/w/night.json'));pos={0:(int(sys.argv[1]),int(sys.argv[2])),2:(int(sys.argv[3]),int(sys.argv[4]))}
    d['hold']=[art(B,*pos[0],PB),'',art(F,*pos[2]),''];json.dump(d,open('/tmp/w/night.json','w'),ensure_ascii=False)
    H=''.join(f'<div style="display:inline-block;width:{24*14}px;margin:12px">{s}</div>' for s in (d['pets'][0],d['pets'][0].replace('</svg>',d['hold'][0]+'</svg>'),d['pets'][2],d['pets'][2].replace('</svg>',d['hold'][2]+'</svg>')));open('/tmp/w/hold.html','w').write('<body style="background:#1B2060;margin:0;white-space:nowrap">'+H)
