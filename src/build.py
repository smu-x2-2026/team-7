import re,sys,subprocess,base64,os
sys.path.insert(0,'/tmp/w')
os.chdir('/tmp/w')
import mkmv,json
MVJ=mkmv.js();h=open('base.html',encoding='utf8').read().replace('@@MOVES@@',MVJ[0]).replace('@@HELP@@',MVJ[1])
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a); h=h.replace(a,b)
r('</style></head>','@@CSS@@</style></head>')
r('<title>바디101</title>','<title>바디101</title><meta name="claude:search" content="단계를 하나씩 깨며 뼈, 근육, 움직임 이름을 외우는 해부학 암기 게임. 이름 맞히기, 카드 뒤집기, 슬라이스 게임을 통과하면 도감 카드를 한 장씩 모은다. 밝은 하늘색 화면에 해골 캐릭터가 나온다.">')
r('R=null,G=0;\n','R=null,G=0,A={};\n')
r('G=d.G||0}','G=d.G||0;A=d.A||{}}')
r('JSON.stringify({S,H,R,G})','JSON.stringify({S,H,R,G,A})')
r('[["home","홈"],["rec","성취도"],["rank","순위"]]','[["map","단계"],["book","도감"],["home","자유 연습"],["rec","성취도"]]')
r('aria-current="page"\':""}>${v}</button>',"aria-current=\"page\"':\"\"}>${TI[k]}${v}</button>")
r('const tabs=n=>',"const TI={map:'<path d=\"M7 27V5M7 6h15l-4 5 4 5H7\" fill=\"#FF6B7F\" stroke=\"#17324D\" stroke-width=\"2.4\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>',book:'<path d=\"M4 7q6-3 11 1 5-4 11-1v17q-6-3-11 1-5-4-11-1zM15 8v17\" fill=\"#6CC6FF\" stroke=\"#17324D\" stroke-width=\"2.4\" stroke-linejoin=\"round\"/>',home:'<path d=\"m6 24 2-7L20 5l5 5-12 12z\" fill=\"#FFC93A\" stroke=\"#17324D\" stroke-width=\"2.4\" stroke-linejoin=\"round\"/>',rec:'<path d=\"M9 5h12v8a6 6 0 0 1-12 0zM9 8H5q0 6 5 6M21 8h4q0 6-5 6M15 19v5M10 25h10\" fill=\"#FFC93A\" stroke=\"#17324D\" stroke-width=\"2.4\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>'};for(const k in TI)TI[k]=`<svg viewBox=\"0 0 30 30\" aria-hidden=\"true\">${TI[k]}</svg>`;\nconst tabs=n=>")
r('({home,rec:record,rank})','({map:()=>map(),book:()=>book(),home,rec:record})')
r('if(!ok)h.miss++;h.last=ok?1:0','if(!ok)h.miss++;h.last=ok?1:0')
r('(R.nw=R.nw||[]).push(id)','if(R&&!P)(R.nw=R.nw||[]).push(id)')
r('h.got=1;if(','h.got=1;if(')
r('if(!R.done){R.done=true;G++}','if(!R.done){R.done=true;G++;gain(10);toast("10포인트를 받았어요!")}')
r('function answer(id){\n','function answer(id){\n  if(P)return P.pick&&P.pick(id);\n')
r('function head(q,t){','function head(q,t,g){')
r('"안쪽에 있는 뼈라 비쳐 보이게 그렸어요":spare()}','"안쪽에 있는 뼈라 비쳐 보이게 그렸어요":g?TYPE[t.type]+" 이름":spare()}')
r('H={};R=null;G=0;home()','H={};R=null;G=0;A={st:{},v:2,mute:A.mute,pt:A.pt,own:A.own,wr:A.wr,att:A.att,sk:A.sk,fx:A.fx};map()')
r('스티커도 사라져요.','단계와 도감, 스티커도 사라져요.')
r('<button class="lnk" id="dl">','<button class="b soft" id="rk">친구 순위 보기</button><button class="lnk" id="dl">')
r('$("dl").onclick','$("rk").onclick=board;$("rk").hidden=!RON();$("dl").onclick')
r('${tabs("rank")}','${tabs("rec")}')
r('img.onload=()=>home()','@@JS@@\nimg.onload=()=>map()')
r('window.__b={get R(){return R}','window.__b={clear,GAME,STG,rounds,overview,page,get A(){return A},get P(){return P},get R(){return R}')
# 움직임: 시작 자세를 옅게 깔고, 끝까지 간 뒤 처음으로 끊어서 돌아가 굽힘과 폄이 헷갈리지 않게
r('<b>101문제 도전</b>','<b>온몸 섞어 풀기</b>');r('온몸을 전부 섞어서','');r('all?"101문제 도전"','all?"온몸 섞어 풀기"');r('101:"101문제 도전"','101:"101문제"');r('<em class="j" aria-hidden="true">101</em></button></div>','</button></div>')
r('<path d="M50 10 61 37 90 39 68 58 75 87 50 71 25 87 32 58 10 39 39 37z" fill="${off','<path d="M50 10 61 37 90 39 68 58 75 87 50 71 25 87 32 58 10 39 39 37z" fill="none" stroke="${off?"#8C8570":"#A86A05"}" stroke-width="27" stroke-linejoin="round"/><path d="M50 10 61 37 90 39 68 58 75 87 50 71 25 87 32 58 10 39 39 37z" fill="${off')
r('viewBox="0 0 100 100" style="transform:rotate(${d}deg)"','viewBox="-6 -6 112 112" style="transform:rotate(${d}deg)"')
import json
PX=json.load(open('pxbase.json',encoding='utf8'))
NIGHT=os.environ.get('PAL','night')=='night';NJ=json.load(open('night.json'))
if NIGHT:
    PX['ti']['sv']=PX['ti']['board']='';PETSVG=json.dumps([[p,w,o] for p,w,o in zip(NJ['pets'],NJ['petw'],NJ['hold'])],ensure_ascii=False);PX['buddy'].update(happy=NJ['hero'],hands=NJ['hero'],hint=NJ['hero'],sad=NJ['sad'],idle=NJ['face']);PX['arw']=NJ['arw'];PX['star']=[NJ['star'][0],NJ['star'][1]]
    PX['star']=[re.sub(r'^<svg[^>]*>|</svg>$','',x) for x in PX['star']]
i=h.index('const TI='); j=h.index('const tabs=n=>',i); h=h[:i]+'const TI='+json.dumps(PX['ti'],ensure_ascii=False)+';\n'+h[j:]
r('function buddy(mood, hands) {','const PB='+json.dumps(PX['buddy'],ensure_ascii=False)+';\nfunction buddy(mood, hands) {\n  const s = PB[hands ? "hands" : mood];return mood === "idle" && !hands ? s : dress(s, 0);')
r('encodeURIComponent(buddy(ok?"happy":"sad")','encodeURIComponent(PB[ok?"happy":"sad"]')
i=h.index('const star=(s,d,off)=>'); j=h.index('\n',i); h=h[:i]+'const PS='+json.dumps(PX['star'])+',star=(s,d,off)=>`<svg width="${s}" height="${s}" viewBox="'+('0 0 12 11' if NIGHT else '0 0 16 16')+'" shape-rendering="crispEdges" aria-hidden="true">${PS[off?0:1]}</svg>`;'+h[j:]
r('encodeURIComponent(PB[ok?"happy":"sad"].replace("<svg",\'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="312"\'))','encodeURIComponent(buddy(ok?"happy":"sad").replace("<svg",\'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480"\'))')
r('c.drawImage(im,275,185,250,163*250/250*1.0)','c.drawImage(im,300,175,200,200)')
i=h.index('const bt=s=>'); j=h.index('\n',i); h=h[:i]+'const bt=s=>s.split(" ").map(x=>SHY[x]||x).join(" ");'+h[j:]
def advjs():
    j=open('adv.js',encoding='utf8').read().replace('@@G2@@',open('games2.js',encoding='utf8').read().replace('@@G3@@',open('games3.js',encoding='utf8').read()).replace('@@SFX@@',open('sfx.js',encoding='utf8').read()))
    if not NIGHT:return j
    a=j.index('function map(from){');b=j.index('/* 단계 안내 */');j=j[:a]+open('night.js',encoding='utf8').read()+j[b:]
    a=j.index('const PH=');b=j.index('\n',a);j=j[:a]+'const PH='+json.dumps([re.sub(r'^<svg[^>]*>|</svg>$','',x) for x in NJ['heart']])+';'+j[b:]
    def q(x,y):
        nonlocal j
        assert j.count(x)==1,(j.count(x),x);j=j.replace(x,y)
    q('viewBox="0 0 13 12"','viewBox="0 0 9 8"')
    q('<h2>${no(i)}단계 완료!</h2>','<h2 class="lg" style="display:flex"><b>${no(i)}단계</b><i>클리어!</i></h2>')
    j=j.replace('<div class="scr">','<div class="scr nt"><div class="sky" aria-hidden="true"><i class="str"></i><i class="hl"></i></div>')
    return j
if NIGHT:
    SKY='<div class="sky" aria-hidden="true"><i class="str"></i><i class="hl"></i></div>'
    r('<div class="scr hm">','<div class="scr hm nt">'+SKY);h=h.replace('<div class="scr">','<div class="scr nt">'+SKY)
    r('<h1>바디<i>101</i></h1><p class="j">오늘은','<h1 class="lg"><b>바디</b><i>101</i></h1><p class="j">오늘은')
    i=h.index('<svg viewBox="28 1090 225 150"');j=h.index('</svg>',i)+6;h=h[:i]+'<i class="p1"></i>'+h[j:]
    i=h.index('<img src="${pic("cdeltoid"');j=h.index('>',i)+1;h=h[:i]+'<i class="p2"></i>'+h[j:]
    i=h.index('data-go="move">');i=h.index('<svg',i);j=h.index('</svg>',i)+6;h=h[:i]+'<i class="p3"></i>'+h[j:]
    i=h.index('data-go="all">');i=h.index('</button>',i);h=h[:i]+'<i class="p4"></i>'+h[i:]
    r('["home","자유 연습"]','["home","연습"],["sv","서바이벌"]');r('home,rec:record})','home,rec:record,sv:survive,board})');r('["rec","성취도"]].map(([k,v])','["rec","성취도"],...(RON()?[["board","랭킹"]]:[])].map(([k,v])')
h=h.replace('@@CSS@@',open('adv.css',encoding='utf8').read()).replace('@@JS@@',advjs())
sys.path.insert(0,'/tmp/w');import pastel
if NIGHT: h=h.replace('/*@@SOFT@@*/',re.sub(r'@(sky|hills|stars|moon|isl|isd|p1|p2|p3|p4)@',lambda m:'url('+NJ[m[1]]+')',open('pal_night.css',encoding='utf8').read().replace('@@SLBG@@',open('slbg.txt').read())+open('g3.css',encoding='utf8').read()))
else: h=pastel.run(h).replace('/*@@SOFT@@*/',open('pal_'+os.environ['PAL']+'.css',encoding='utf8').read()+open('soft.css',encoding='utf8').read())
# 글꼴: 이 파일에 쓰인 글자만
chars=''.join(sorted(set(c for c in h if ord(c)>31)))
open('chars.txt','w',encoding='utf8').write(chars)
if not os.path.exists('Jua.ttf'):
    subprocess.check_call(['curl','-sSfL','-o','Jua.ttf','https://raw.githubusercontent.com/google/fonts/main/ofl/jua/Jua-Regular.ttf'])
subprocess.check_call(['python3','-I','mkfont.py','neodgm.ttf','f11h.ttf','16','0','1','1'])
subprocess.check_call(['pyftsubset','f11h.ttf','--text-file=chars.txt','--flavor=woff2','--output-file=jua.woff2','--layout-features=','--no-hinting'])
f=base64.b64encode(open('jua.woff2','rb').read()).decode()
old=open('data3.txt',encoding='utf8').read()
h=h.replace('font-family:"Pretendard","Apple SD Gothic Neo"','font-family:"JuaSub","Pretendard","Apple SD Gothic Neo"').replace('system-ui,sans-serif;color:var(--mid)','"JuaSub",sans-serif;color:var(--mid)').replace('system-ui,sans-serif','"JuaSub",sans-serif') if 0 else h.replace('font-family:"Pretendard"','font-family:"JuaSub","Pretendard"').replace('13px system-ui,sans-serif','13px "JuaSub",sans-serif')
# 둥근모꼴은 16px 격자 글씨라 16, 24, 32px에서 가장 또렷함
def snap(m):
    v=float(m[2]);v=v if v<13 else 16 if v<20 else 24 if v<30 else 32 if v<40 else 48 if v<56 else 64
    return m[1]+('%g'%v)+'px'
e=h.index('</style>');h=re.sub(r'(font(?:-size)?:)([0-9.]+)px',snap,h[:e])+h[e:]
h=h.replace('@@DATA3@@',re.sub(r'base64,[A-Za-z0-9+/=]+',lambda m:'base64,'+f,old,count=1))
small=subprocess.run(['node_modules/.bin/esbuild','--loader=css','--minify','--charset=utf8'],input=open('adv.css',encoding='utf8').read(),capture_output=True,text=True,check=True).stdout
def out(name,src):
    global h
    if 'mb' in name and name[:3]=='v13': h=h.replace(open('adv.css',encoding='utf8').read(),small)
    L=open(src,encoding='utf8').read().split('\n'); L[131]=L[131].rstrip().rstrip(';') if 'mb' in name else L[131]
    BX_=json.load(open('/tmp/b3/bx1.json'));_b=json.load(open('/tmp/b3/bx.json'));BX_.update({k:v for k,v in _b.items() if k not in BX_})
    y=h;t='lo' if 'mb' in name else 'hi';B_=json.load(open(f'/tmp/b3/bn_{t}.json'));B_['b'].update(json.load(open('oss.json'))[t] );RG=json.load(open('/tmp/b3/reg.json'))['reg']
    L[58]='<script>window.SKELETON_PLATE="data:image/'+("webp" if t=="hi" else "avif")+';base64,'+B_['p']+'";window.BONE_REGIONS='+json.dumps(RG,separators=(',',':'))+';window.B3='+json.dumps(B_['b'],separators=(',',':'))+';window.BX='+json.dumps(BX_,separators=(',',':'))+';window.MV='+open(f'/tmp/b3/mv_{t}.json').read()+'</script>'
    if 'mb' in name:
        i=y.rindex('<script>')+8; j=y.rindex('</script>')
        y=y[:i]+subprocess.run(['node_modules/.bin/esbuild','--loader=js','--minify-whitespace','--minify-syntax','--charset=utf8'],input=y[i:j].replace('@@DATA131@@','D131();'),capture_output=True,text=True,check=True).stdout.strip().replace('D131()','@@DATA131@@'.join(['','']),1)+y[j:]
    _m=open(f'm3_{t}.json').read();_i=_m.index('{');_o,_e=json.JSONDecoder().raw_decode(_m[_i:]);[_o['c'].pop(k,None) for k in ('ethmoid','lacrimal','palatine','concha','vomer','hyoid')];_m=_m[:_i]+json.dumps(_o,ensure_ascii=False,separators=(',',':'))+_m[_i+_e:]
    L[131]=_m+(';' if t=='hi' else '') # 근육 그림(dia.py, calf.py 다음 recol.py)
    x=y.replace('@@DATA58@@',L[58]).replace('@@DATA131@@',L[131]); assert '@@' not in x.replace(L[58],'').replace(L[131],'')
    open(name,'w',encoding='utf8').write(x); print(name,len(x.encode()))
if os.environ.get('ONE'): out('pal_'+os.environ['PAL']+'.html','/mnt/user-data/uploads/a6130512-index.html'); sys.exit()
h=h.replace('@@WEAR@@',open('wear.json',encoding='utf8').read());assert '@@PETS@@' in h;h=h.replace('@@PETS@@',PETSVG)
VER=os.environ.get('V','v68');assert '색과 보는 방향을 바꿔 그렸어요.</p>' in h;h=h.replace('색과 보는 방향을 바꿔 그렸어요.</p>','색과 보는 방향을 바꿔 그렸어요.<br>바디101 '+VER+'</p>') # 화면 맨 아래 버전 표시
out('v13.html','/mnt/user-data/uploads/a6130512-index.html')
out('v13_2mb.html','/tmp/x/바디101_2MB이하.html');
