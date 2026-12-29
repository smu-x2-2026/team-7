from strip import *
def go(k):
    fs,cm=STR[k];n,h,c,_=P(*fs[0]);cm=cm or c;Ts=[P(*f)[3] for f in fs];I=np.eye(4)
    if k=='inv':h={b for b in h if 'talus' not in b}
    st=[b for b in n if b not in h and all(np.allclose(T.get(b,I),Ts[0].get(b,I),atol=1e-3) for T in Ts)]
    _,O=pickle.load(open(f's_{k}.pkl','rb'));pickle.dump((draw(sorted(st),set(),cm,W,H,Ts[0]) if st else np.zeros_like(O[0]),O),open(f's_{k}.pkl','wb'))
for k in list(STR)[int(sys.argv[1])::4]:go(k)
