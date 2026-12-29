import cv2,numpy as np,glob,json,os
o={}
for f in glob.glob('/tmp/b3/b_*.png'):
    a=cv2.imread(f,-1).astype(int);y=(a[...,2]-a[...,0]>70)&(a[...,3]>200);n,l,s,c=cv2.connectedComponentsWithStats(y.astype(np.uint8));k=[i for i in range(1,n) if s[i,4]>60]
    x0=min(s[i,0] for i in k);y0=min(s[i,1] for i in k);x1=max(s[i,0]+s[i,2] for i in k);y1=max(s[i,1]+s[i,3] for i in k);v=min(480,max(170,max(x1-x0,y1-y0)*1.16));cx=min(max((x0+x1)/2,v/2),480-v/2);cy=min(max((y0+y1)/2,v/2),520-v/2);o[os.path.basename(f)[2:-4]]=[int(cx-v/2),int(cy-v/2),int(v)]
json.dump(o,open('/tmp/b3/bx.json','w'),separators=(',',':'));print(o)
