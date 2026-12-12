from opt419 import *
k=parse(open('out385').read().splitlines()[-4])
def delta(k):
 s=decode(ct(419),k)
 print('score',sum(c==t for c,t in zip(s,full)))
 for l in [mapping(385,k[:i]) for i in [3,0,1,2]]:
  print(''.join('.' if s[i]==full[i] else '#' for i in l))
d=decode(ct(419),k)
for j in range(0,385,20):print(full[j:j+20],d[j:j+20],''.join('.' if x==y else '#' for x,y in zip(full[j:j+20],d[j:j+20])))
delta(k)
