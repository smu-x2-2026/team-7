from sk3 import *
def G(rx):return {b for b in BN if re.search(rx,b)}
def side(s):
    hand=G(rf'{s} (capitate|hamate|lunate|scaphoid|trapezium|trapezoid|triquetral|pisiform)$|{s} \w+ metacarpal|of {s} .*(finger|thumb)$');foot=G(rf'{s} (talus|calcaneus|cuboid)|of {s} .*toe$|of {s} foot|{s} .*(metatarsal|cuneiform)')
    return dict(hand=hand,foot=foot,fore={f'{s} radius',f'{s} ulna'},um={f'{s} humerus'},scap={f'{s} scapula'},clav={f'{s} clavicle'},fem={f'{s} femur'},shin={f'{s} tibia',f'{s} fibula',f'{s} patella'})
RS,LS=side('right'),side('left')
SKULL=G(r'^(mandible|ethmoid|vomer)$|(frontal|occipital|sphenoid|parietal|temporal|zygomatic|nasal|lacrimal|palatine) bone|maxilla|tooth|concha');JAW=G(r'^mandible$|lower .*tooth');CERV=G('cervical vertebra|^atlas$|^axis$|hyoid|disk of axis');RIB=G(r'rib$|costal cart|manub|sternum|xiph');THO=G('thoracic');LUM=G('lumbar');PEL=G('hip bone|sacrum|coccyx');TRUNK=RIB|THO|LUM
def sphere(P):
    A=np.c_[2*P,np.ones(len(P))];x=np.linalg.lstsq(A,(P**2).sum(1),rcond=None)[0];return x[:3]
def joints(s):
    x=-1 if s=='right' else 1;J={};h=pts(f'{s} humerus');z=h[:,2].max();t=h[h[:,2]>z-45];m=np.median(t[:,0]*x);J['sh']=sphere(t[t[:,0]*x<m]);b=h[h[:,2]<h[:,2].min()+22];J['el']=np.array([(b[:,0].min()+b[:,0].max())/2,b[:,1].mean(),b[:,2].mean()]);J['elax']=None
    r=pts(f'{s} radius');u=pts(f'{s} ulna');lo=r[r[:,2]<r[:,2].min()+12];J['wr']=(lo.mean(0)*.7+u[u[:,2]<u[:,2].min()+12].mean(0)*.3);J['rhead']=r[r[:,2]>r[:,2].max()-12].mean(0);J['udist']=u[u[:,2]<u[:,2].min()+14].mean(0)
    f=pts(f'{s} femur');t=f[f[:,2]>f[:,2].max()-60];J['hip']=sphere(t[t[:,0]*x<np.percentile(t[:,0]*x,40)]);k=f[f[:,2]<f[:,2].min()+45];J['kn']=np.array([k[:,0].mean(),k[:,1].mean(),f[:,2].min()+24]);a=pts(f'{s} talus');J['an']=np.array([a[:,0].mean(),a[:,1].mean()+6,a[:,2].max()-12])
    return J
RJ,LJ=joints('right'),joints('left')
def ap(T,names,M):
    for n in names:T[n]=M@T.get(n,np.eye(4))
X,Y,Zx=(1,0,0),(0,1,0),(0,0,1)
def arm(T,s,sh=0,ab=0,el=0,wr=0):
    """도 단위. sh 굽힘(+앞) ab 벌림 el 팔꿈치 굽힘 wr 손목 굽힘"""
    S,J=(RS,RJ) if s=='r' else (LS,LJ);d=1 if s=='r' else -1
    if wr:ap(T,S['hand'],rot(J['wr'],X,-wr))
    if el:ap(T,S['hand']|S['fore'],rot(J['el'],X,-el))
    if ab:ap(T,S['hand']|S['fore']|S['um'],rot(J['sh'],Y,d*ab))
    if sh:ap(T,S['hand']|S['fore']|S['um'],rot(J['sh'],X,-sh))
    return S['hand'],S['fore'],S['um']
