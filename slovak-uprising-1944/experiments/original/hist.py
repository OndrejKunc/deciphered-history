from gen import *
from math import comb
from fractions import Fraction
from collections import defaultdict
def overlap(a,b):
 if len(a)>len(b):a,b=b,a
 pos=sum((C(a)-C(b)).values());neg=sum((C(b)-C(a)).values())
 probs={(0,0):1}
 for k in sorted((C(a)+C(b)).values(),reverse=True):
  nxt=defaultdict(int)
  for z in range(max(-neg, -k)+((k-max(-neg,-k))%2),min(pos,k)+1,2):
   w=comb(k,(k+z)//2)
   for (u,v),freq in probs.items():
    i=u+max(0,z);j=v+max(0,-z)
    if i<=pos and j<=neg:nxt[i,j]+=w*freq
  probs=nxt
 n=sum(v for (u,w),v in probs.items() if w-u==neg-pos)
 return pos,neg,len(a)-pos,pos+neg, float(Fraction(n,comb(len(a)+len(b),len(a))))
for f in get,ct:
 for a,b in [(410,414),(411,415),(410,419),(414,419)]:
  print(f.__name__,a,b,overlap(f(a),f(b)))
