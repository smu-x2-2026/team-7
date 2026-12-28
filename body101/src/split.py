import sys,re
L=open(sys.argv[1],encoding='utf8').read().split('\n')
for i,l in enumerate(L):
    if len(l)>50000: print(i,len(l),l[:60]); open(f'data{i}.txt','w',encoding='utf8').write(l); L[i]=f'@@DATA{i}@@'
open('base.html','w',encoding='utf8').write('\n'.join(L))
