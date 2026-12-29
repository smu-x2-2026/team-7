from bones import *
P_=np.concatenate([pts(b) for b in ALLB]);zt,zb=P_[:,2].max(),P_[:,2].min();S=1932/(zt-zb);print(zt,zb,S,P_[:,0].min(),P_[:,0].max(),{k:len(v) for k,v in D.items()})
W,H=1680,2240;zc=zb+(2116-1120)/S  # 화면 가운데 높이
out=np.zeros((H,W,4),np.uint8);reg={k:'' for k in D};box={}
for sd,az,ax in(('F',0,452),('B',180,1228)):
    x0=0 if sd=='F' else 840;c=cam((0,0,zc),az,H/S);im=draw(ALLB,set(),c,1680,H,lw=3) if 0 else None
    # 몸 가운데가 화면 가운데(840)에 오게 그린 뒤 잘라 붙임
    im=draw(ALLB,set(),c,1200,H,ss=2,lw=3);out[:,x0:x0+840]=im[:,600-(ax-x0):600-(ax-x0)+840]
    win=Win(1200,H);ids=list(D);who={b:i for i,k in enumerate(ids) for b in D[k]}
    I=win.shot([act(b,((who.get(b,-1)+2)*6/255,0,0),0) for b in ALLB],c)[0][:,:,2]
    for i,k in enumerate(ids):
        m=(I==(i+2)*6).astype(np.uint8)[:,600-(ax-x0):600-(ax-x0)+840];cs,hr=cv2.findContours(cv2.resize(m,None,fx=1,fy=1),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        for q in cs:
            if cv2.contourArea(q)<(14 if k not in('nasal','atlas','axis') else 5):continue
            q=cv2.approxPolyDP(q,.7,True)[:,0]+[x0,0];d=np.diff(q,axis=0);
            if len(q)<3:continue
            reg[k]+=f'M{q[0][0]} {q[0][1]}l'+' '.join(f'{a} {b}' for a,b in d)+'z'
cv2.imwrite('plate.png',out);json.dump(dict(reg=reg,S=S,zc=zc),open('reg.json','w'));print({k:len(v) for k,v in reg.items()},sum(map(len,reg.values())))
