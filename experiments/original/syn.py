from gen import *
from random import Random
for i in [410,414]:
 for opt in [0,1]:
  k=open(str(i)+'k').read().splitlines();s=''.join(open('slovak').read().split())
  n=len(k[0])-5
  pt=(P+s[14250:])[:n]
  if opt: pt=s[123456:][:n]
  widths=[int(x.split()[0]) for x in k[1:]]
  c,ks=control(widths,120,pt,kind=1,a=3)
  with open('test%d_%d'%(i,opt),'w')as f:
   print(c[:40]+'abcde'+c[40:],file=f)
   for t in ks:print(len(t),*t,file=f)
   print(pt,file=f)
