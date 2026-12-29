from mv3 import *
import pickle,io,time
from PIL import Image
ls=lambda a,b,n:[a+(b-a)*i/(n-1) for i in range(n)]
seq=lambda i,ts:[(i,t) for t in ts]
c0=lambda c,h,a=0,e=0:cam(c,a,h,e)
STR={ # 이름:(자세 목록, 카메라)
'sh':(seq('she',ls(1,.2,5))+seq('shf',ls(0,1,11)),c0((0,-150,1320),1480,90)),
'shc':(seq('shc',ls(0,1,17)[:-1]),c0((0,-150,1320),1480,90)),
'sha':(seq('sha',ls(0,1,9)),c0((0,0,1130),1860)),
'shh':(seq('shh',[-.25,-.125]+ls(0,1,9)),c0((0,-250,1200),1860,0,89.9)),
'shr':(seq('sho',ls(1,1/7,7))+seq('shi',ls(0,1,8)),c0((0,-190,1200),1160,0,89.9)),
'scv':(seq('scu',[-.68,-.45,-.22]+ls(0,1,5)),None),
'sch':(seq('scp',[-.62,-.41,-.2]+ls(0,1,5)),None),
'scx':(seq('scx',ls(0,1,9)),None),
'el':(seq('elf',ls(0,1,11)),None),
'pro':(seq('pro',ls(0,1,11)),None),
'wr':(seq('wre',ls(1,1/6,6))+seq('wrf',ls(0,1,8)),None),
'wrd':(seq('wru',ls(1,.2,5))+seq('wrr',ls(0,1,5)),None),
'fi':(seq('fif',[-.12]+ls(0,1,10)),None),
'fia':(seq('fia',[-.35,-.15]+ls(0,1,6)),None),
'tho':(seq('tho',ls(0,1,10)),None),
'hif':(seq('hif',ls(0,1,10)),None),
'hie':(seq('hie',ls(0,1,7)),None),
'hia':(seq('hia',ls(0,1,9)),c0((0,0,540),1400)),
'hir':(seq('hio',ls(1,1/6,6))+seq('hii',ls(0,1,7)),None),
'kne':(seq('kne',ls(0,1,9)),c0((0,-400,640),1180,90)),
'knf':(seq('knf',ls(0,1,10)),None),
'an':(seq('apf',ls(1,1/6,6))+seq('adf',ls(0,1,5)),c0((RJ['an'][0],-95,105),450,90)),
'inv':(seq('inv',ls(1,.2,5))+seq('eve',ls(0,1,5)),None),
'to':(seq('toe',ls(1,1/6,6))+seq('tof',ls(0,1,7)),None),
'ne':(seq('nee',ls(1,1/6,6))+seq('nef',ls(0,1,7)),None),
'nel':(seq('nel',ls(0,1,8)),None),
'ner':(seq('ner',ls(0,1,10)),None),
'tr':(seq('trf',[-.32,-.21,-.1]+ls(0,1,9)),None),
'trl':(seq('trl',ls(0,1,8)),None),
'trr':(seq('trr',ls(0,1,9)),None),
'jw':(seq('jwo',ls(0,1,7)),None)}
W,H=480,520
def strip(k):
    fs,cm=STR[k];n,h,c,_=P(*fs[0]);cm=cm or c
    if k=='inv':h={b for b in h if 'talus' not in b}
    mv=set(h)
    for i,t in fs:mv|=set(P(i,t)[3])
    base=draw(sorted(set(n)-mv),set(),cm,W,H,{});O=[]
    B=base[...,:3]*(base[...,3:]/255.)+np.array(BG)*(1-base[...,3:]/255.)
    for id,t in fs:
        _,_,_,T=P(id,t)
        f=draw(sorted(n),h,cm,W,H,T);O.append(f)
    pickle.dump((base,np.stack(O)),open(f'/tmp/b3/s_{k}.pkl','wb'))
if __name__=='__main__':
    ks=sys.argv[1].split(',')
    for k in ks:
        if not os.path.exists(f'/tmp/b3/s_{k}.pkl') or len(sys.argv)>2:t=time.time();strip(k);print(k,len(STR[k][0]),round(time.time()-t),flush=True)
