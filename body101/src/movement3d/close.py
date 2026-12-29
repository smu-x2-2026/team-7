from bones import *
import time
HD=lambda c=(0,-95,1530),az=0,el=0,h=300:cam(c,az,h,el)
R=lambda n:pts(n).mean(0)
def ctr(k,s='right'):
    L=[b for b in D[k] if b.startswith(s) or f' {s} ' in b] or list(D[k]);p=np.concatenate([pts(b) for b in L]);return (p.min(0)+p.max(0))/2,p
V=dict(frontal=HD(el=8),parietal=HD(az=125,el=28),temporal=HD(az=85),occipital=HD(az=180,el=-8),zygomatic=HD(az=38),nasal=HD(az=22,h=230),maxilla=HD(az=20,h=270,c=(0,-95,1510)),mandible=HD(az=35,el=5,h=280,c=(0,-90,1500)),
 atlas=(170,-12,210),axis=(170,-12,210),cerv37=(160,0,230),thoracic=(155,0,470),lumbar=(155,0,330),sacrum=(180,0,270),coccyx=(180,0,190),sternum=(0,0,360),clavicle=(0,12,300),scapula=(180,0,330),humerus=(0,0,470),radius=(0,0,400),ulna=(0,0,400),carpals=(0,0,170),metacarpals=(0,0,215),phal_h=(0,0,230),femur=(180,0,640),patella=(15,0,270),tibia=(0,0,560),fibula=(20,0,560),tarsals=(62,28,300),metatarsals=(62,28,290),phal_f=(50,35,270),ischium=(25,-8,330),pubis=(0,-5,330),ilium=(12,3,360),rib1=(0,22,330),ribs=(0,0,560))
AL=RS['hand']|RS['fore']|RS['um']|LS['hand']|LS['fore']|LS['um']
def one(k):
    v=V[k]
    if len(v)==3:
        c,p=ctr(k,'xx' if k in('ilium','ischium','atlas','axis','cerv37','thoracic','lumbar','sacrum','coccyx','sternum','pubis','rib1','ribs','clavicle') and k!='clavicle' else 'right');v=cam(c,v[0],v[2],v[1])
    hide=set()
    if k in('atlas','axis','cerv37'):hide=G('^occipital|parietal|^mandible|lower .*tooth|temporal') if k!='cerv37' else set()
    if k in('coccyx','ischium'):hide=LS['fem']|RS['fem'] if k=='ischium' else set()
    if k in('scapula','ribs'):hide=AL if k=='ribs' else set()
    if k in('tarsals','metatarsals','phal_f'):hide=LS['foot']|LS['shin']
    N_=[b for b in ALLB if b not in hide];im=draw(N_,D[k],v,480,520);cv2.imwrite(f'b_{k}.png',im)
if __name__=='__main__':
    for k in list(V)[int(sys.argv[1])::4]:one(k)
