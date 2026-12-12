from bcheck import *
from itertools import permutations,product
def test(num,pt,kl):
 s=ct(num)
 print(len(s),len(pt),s,pt)
 diff(s,pt)
 best=[]
 for order in permutations(kl):
  for r in product(*[range(len(k)) for k in order]):
   if r[0]!=r[1] or r[0]!=r[2]: continue
   op=[[(v-k[j])%len(k) for v in k] for k,j in zip(order,r)]
   txt=decode(s,op)
   best.append((sum(c==d for c,d in zip(txt,pt)),r[0]+1,tuple(map(len,order)),txt))
 print(sorted(best,reverse=True)[:3])
pg='galvanekmusibezpodmienecnenastupitstvrtokjednastyriseptemberxzariadostatnex'
for a in [bernkey,keys]:
 test(413,pg,a);test(408,b,a)
