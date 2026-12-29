from rig import *
import sys
E4=lambda v:np.block([[np.eye(3),np.array(v,float)[:,None]],[np.zeros((1,3)),np.ones((1,1))]])
A=lambda S:S['hand']|S['fore']|S['um'];LEG=lambda S:S['foot']|S['shin']|S['fem'];AL=A(RS)|A(LS)
SD=[(RS,RJ,1),(LS,LJ,-1)];ALL=set(BN)
ORD='first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth'.split()
CV=['atlas','axis']+[f'{o} cervical vertebra' for o in ORD[2:7]];LV=[f'{o} lumbar vertebra' for o in ORD[:5]]
HEADG=SKULL|{'hyoid bone'};TH=RIB|THO|RS['scap']|LS['scap']|RS['clav']|LS['clav']|AL|CERV|SKULL
def chain(T,vs,top,ax,deg):  # 아래 뼈부터 조금씩 나눠 굽힘. vs: 위에서 아래 순서
    n=len(vs);M=np.eye(4)
    for v in vs[::-1]:
        c=np.r_[pts(v).mean(0),1];p=pts(v);c[2]=p[:,2].min();M=rot((M@c)[:3],(M[:3,:3]@np.array(ax,float)) if ax[2] else ax,deg/n)@M;ap(T,{v}|{b for b in ALL if b=='intervertebral disk of '+v},M)
    ap(T,top,M)
def elev(T,S,J,d,z=0,wr=0,up=0,arm=0):
    s=list(S['scap'])[0];c=pts(s).mean(0);
    if arm:ap(T,A(S),rot(J['sh'],Y,d*arm))
    M=E4((0,0,z))@rot((0,-100,0),Zx,d*wr)@rot(c,Y,d*up);ap(T,S['scap'],M);g=(M@np.r_[J['sh'],1])[:3];ap(T,A(S),E4(g-J['sh']))
    cl=pts(list(S['clav'])[0]);i=cl[np.argmin(np.abs(cl[:,0]))];a=J['sh']-i;b=g-i;ax=np.cross(a,b);l=np.linalg.norm(ax)
    if l>1e-6:ap(T,S['clav'],rot(i,ax,math.degrees(math.atan2(l,a@b))))
def leg(T,S,J,d,hp=0,kn=0,ab=0,ro=0,an=0):
    if an:ap(T,S['foot'],rot(J['an'],X,-an))
    if kn:
        pt={b for b in S['shin'] if 'patella' in b};ap(T,S['foot']|(S['shin']-pt),rot(J['kn'],X,kn));ap(T,pt,rot(J['kn'],X,kn*.55))
    M=rot(J['hip'],Y,d*ab)@rot(J['hip'],Zx,d*ro)@rot(J['hip'],X,-hp);ap(T,LEG(S),M)
FI={'index finger':'second','middle finger':'third','ring finger':'fourth','little finger':'fifth'}
def fing(f):return [x for x in(f'proximal phalanx of right {f}',f'middle phalanx of right {f}',f'distal phalanx of right {f}') if x in ALL]
def ends(n,ref):
    P=pts(n);c=P.mean(0);u=np.linalg.svd((P-c)[::3],full_matrices=False)[2][0];t=(P-c)@u;a,b=c+u*t.min(),c+u*t.max();return (a,b) if np.linalg.norm(a-ref)<np.linalg.norm(b-ref) else (b,a)
def curl(T,f,deg,nrm):
    F_=fing(f);mc=pts(f'right {FI[f]} metacarpal bone').mean(0) if f in FI else None
    for i in range(len(F_)-1,-1,-1):
        a,b=ends(F_[i],mc if i==0 else pts(F_[i-1]).mean(0));ax=np.cross(b-a,nrm);ap(T,F_[i:],rot(a,ax,deg[i]))
TOE=['big toe','second toe','third toe','fourth toe','little toe'];FNG=G(r'phalanx of right .*finger$');THB={'right first metacarpal bone','right trapezium'}|G('phalanx of right thumb$')
H1=ALL-A(LS);U=RIB|THO|CERV|SKULL|{'hyoid bone'}|LUM|PEL
def tip(T,p,n):return (T.get(n,np.eye(4))@np.r_[p,1])[:3]
PALM=(0,-1,0)
def P(id,t):
    """움직임 하나의 자세: 보일 뼈, 노란 뼈, 카메라, 뼈마다의 회전"""
    T={};L=lambda a,b:a+(b-a)*t;r='r'
    side=lambda c,h:cam(c,90,h);front=lambda c,h,el=0:cam(c,0,h,el);back=cam((0,0,1290),180,620);top=lambda c,h:cam(c,0,h,89.9)
    if id in('shf','she','shc'):
        arm(T,r,sh={'shf':L(0,165),'she':L(0,-48),'shc':L(0,360)}[id]);return H1,A(RS),side((0,-150,1290),1500) if id=='shc' else side((0,-150,1270),1330) if id=='shf' else side((0,-40,1230),900),T
    if id in('sha','shd'):[arm(T,s,ab=L(0,80) if id=='sha' else L(80,-6)) for s in'rl'];return ALL,AL,front((0,0,1130),1560),T
    if id in('shh','shx'):
        for (S,J,d),s in zip(SD,'rl'):arm(T,s,ab=76);ap(T,A(S),rot(J['sh'],Zx,d*(L(0,88) if id=='shh' else L(88,-22))))
        return ALL-LEG(RS)-LEG(LS),AL,top((0,-230,1200),1500),T
    if id in('shi','sho'):
        for (S,J,d),s in zip(SD,'rl'):arm(T,s,el=88);ap(T,A(S),rot(J['sh'],Zx,d*(L(0,62) if id=='shi' else L(0,-58))))
        return ALL-LEG(RS)-LEG(LS),AL,top((0,-190,1200),900 if id=='shi' else 980),T
    if id[:2]=='sc':
        for S,J,d in SD:
            k=dict(scu=dict(z=L(0,38)),scd=dict(z=L(8,-26)),scp=dict(wr=L(0,24)),scr=dict(wr=L(6,-15)),scx=dict(up=L(0,42),arm=L(0,72)),scy=dict(up=L(42,-6),arm=L(72,0)))[id];elev(T,S,J,d,**k)
        return ALL,RS['scap']|LS['scap'],back,T
    if id in('elf','ele'):arm(T,r,el=L(0,130) if id=='elf' else L(125,0));return H1,RS['hand']|RS['fore'],side((0,-190,1130),760),T
    if id in('pro','sup'):
        a,b=RJ['rhead'],RJ['udist'];ap(T,RS['hand']|{'right radius'},rot(a,b-a,L(0,165) if id=='pro' else L(165,0)));w=RJ['wr'];return A(RS),RS['hand']|{'right radius'},front((w[0]+8,0,w[2]+35),500),T
    if id in('wrf','wre'):
        q={};arm(q,r,el=88);arm(T,r,el=88,wr=L(0,68) if id=='wrf' else L(0,-62));c=tip(q,RJ['wr'],'right radius');return A(RS),RS['hand'],side((0,c[1]-20,c[2]),430),T
    if id in('wrr','wru'):ap(T,RS['hand'],rot(RJ['wr'],Y,L(0,22) if id=='wrr' else L(0,-34)));w=RJ['wr'];return A(RS),RS['hand'],front((w[0]-6,0,w[2]-55),370),T
    w=RJ['wr'];hc=(w[0]-6,0,w[2]-75)
    if id in('fif','fie'):
        k=L(0,1) if id=='fif' else L(1,-.12);[curl(T,f,(70*k,80*k,45*k),PALM) for f in FI];return A(RS),FNG,cam((w[0]-5,w[1]-15,w[2]-70),62,330),T
    if id in('fia','fid'):
        for f,g in(('index finger',16),('middle finger',0),('ring finger',-13),('little finger',-26)):
            a=ends(fing(f)[0],pts(f'right {FI[f]} metacarpal bone').mean(0))[0];k=L(0,1) if id=='fia' else L(1,-.35);ap(T,fing(f),rot(a,Y,g*k))
        return A(RS),FNG,front(hc,320),T
    if id=='tho':
        m='right first metacarpal bone';a,b=ends(m,pts('right trapezium').mean(0));fs=THB-{'right trapezium'}
        ap(T,G('distal phalanx of right thumb$'),rot(ends('distal phalanx of right thumb',b)[0],np.cross(ends('distal phalanx of right thumb',b)[1]-ends('distal phalanx of right thumb',b)[0],(1,-.4,0)),L(0,25)))
        ap(T,fs,rot(a,Y,L(0,-52)));ap(T,fs,rot(a,(0,0,1),L(0,34)));curl(T,'little finger',(L(0,45),L(0,40),L(0,20)),PALM);return A(RS),fs|set(fing('little finger')),front(hc,320),T
    if id in('hif','hie'):leg(T,RS,RJ,1,hp=L(0,95) if id=='hif' else L(0,-28),kn=L(0,90) if id=='hif' else 0);return ALL-A(RS)-A(LS),LEG(RS),side((0,-160 if id=='hif' else -60,560),1220),T
    if id in('hia','hid'):
        for S,J,d in SD:leg(T,S,J,d,ab=L(0,36) if id=='hia' else L(36,-3))
        return ALL-A(RS)-A(LS),LEG(RS)|LEG(LS),front((0,0,530),1230),T
    if id in('hii','hio'):
        for S,J,d in SD:leg(T,S,J,d,ro=L(0,42) if id=='hii' else L(0,-48))
        return ALL-A(RS)-A(LS),LEG(RS)|LEG(LS),front((0,-60,470),1080,20),T
    if id in('kne','knf'):
        if id=='kne':
            for S,J,d in SD:leg(T,S,J,d,hp=86,kn=L(86,0) if d==1 else 86)
            return ALL-A(RS)-A(LS),RS['shin']|RS['foot'],side((0,-360,680),1000),T
        leg(T,RS,RJ,1,kn=L(0,122));return ALL-A(RS)-A(LS),RS['shin']|RS['foot'],side((0,-10,440),1000),T
    ft=RS['foot'];ta={'right talus'}
    if id in('apf','adf'):leg(T,RS,RJ,1,an=L(0,-42) if id=='apf' else L(0,24));return LEG(RS),ft,side((0,-95,125),430),T
    if id in('inv','eve'):
        for S,J,d in SD:c=J['an']-np.array([0,0,18]);ap(T,{b for b in S['foot'] if 'talus' not in b},rot(c,(0,1,.25),d*(L(0,-30) if id=='inv' else L(0,24))))
        return LEG(RS)|LEG(LS),RS['foot']|LS['foot'],front((0,0,120),400,8),T
    if id in('tof','toe'):
        tz=G('phalanx of right .*toe$');q=pts('proximal phalanx of right big toe');a=q[np.argmax(q[:,1])]
        for f in TOE:
            pr=pts(f'proximal phalanx of right {f}');a=pr[pr[:,1]>pr[:,1].max()-5].mean(0);k=L(0,38) if id=='tof' else L(0,-52);fs=G(f'phalanx of right {f}$');ap(T,{b for b in fs if 'proximal' not in b},rot(a+np.array([0,-(pr[:,1].max()-pr[:,1].min()),-3]),X,k*.6 if id=='tof' else 0));ap(T,fs,rot(a,X,k))
        return LEG(RS),tz,cam((RJ['an'][0],-140,55),62,260,12),T
    if id in('nef','nee'):chain(T,CV,HEADG,X,L(0,48) if id=='nef' else L(0,-48));return ALL,CERV|SKULL|HEADG,side((0,-90,1460),620),T
    if id=='nel':chain(T,CV,HEADG,Y,L(0,36));return ALL,CERV|HEADG,front((0,0,1460),620),T
    if id=='ner':chain(T,CV,HEADG,Zx,L(0,68));return ALL,CERV|HEADG,front((0,0,1460),620),T
    top_=TH|HEADG
    if id in('trf','tre'):chain(T,LV,top_,X,L(0,62) if id=='trf' else L(48,-20));return ALL,(TH|LUM|HEADG)-AL,side((0,-170,1130),1320),T
    if id=='trl':chain(T,LV,top_,Y,L(0,30));return ALL,(TH|LUM|HEADG)-AL,front((60,0,1130),1300),T
    if id=='trr':chain(T,LV,top_,Zx,L(0,42));return ALL,(TH|LUM|HEADG)-AL,front((0,0,1160),1180,14),T
    if id in('jwo','jwc'):
        m=pts('mandible');c=m[m[:,2]>m[:,2].max()-8].mean(0);ap(T,JAW,rot((0,c[1],c[2]),X,L(0,24) if id=='jwo' else L(24,0)));return SKULL|CERV,JAW,cam((0,-110,1530),62,330),T
IDS='shf she sha shd shh shx shi sho shc scu scd scp scr scx scy elf ele pro sup wrf wre wrr wru fif fie fia fid tho hif hie hia hid hii hio kne knf apf adf inv eve tof toe nef nee nel ner trf tre trl trr jwo jwc'.split()
BG=(255,231,221)
def frame(id,t,W=480,H=520,ghost=None):
    n,h,c,T=P(id,t);im=draw(sorted(n),h,c,W,H,T);bg=np.full((H,W,3),BG,np.uint8)
    if ghost is not None:bg=(bg*(1-ghost)+ghost*np.array((120,190,240))).astype(np.uint8)
    a=im[...,3:]/255.;return (im[...,:3]*a+bg*(1-a)).astype(np.uint8),n,h,c,T
def ghost(id,W=480,H=520):
    n,h,c,T=P(id,0);m=draw(sorted(h),h,c,W,H,T,ss=1,lw=1)[...,3:]/255.;return m*.34
if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2])
    for id in IDS[k::4]:
        for j,t in enumerate((0,1)):cv2.imwrite(f'/tmp/b3/t_{id}_{j}.png',frame(id,t,240,260)[0])
