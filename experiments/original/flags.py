def d(i):return str(i)+'0'+str(i+1) if i>=10 else ''.join(str((i+j)%10) for j in range(5))
from itertools import product
from collections import Counter
def possibilities(s,k):
 for nums in product(range(1,23),repeat=len(s)-len(k)):
  ss=''.join(s);ds=''.join(map(d,k+list(nums)))
  if all(ds[j]==ds[ss.index(c)] for j,c in enumerate(ss)):
   f=dict(zip(ss,ds));counts=Counter(f.values())
   if max(counts.values())<=3 and list(counts.values()).count(3)<=6:yield nums,sorted((i,''.join(c for c in f if f[c]==str(i))) for i in range(10))
for s,k in [(['gsbrk','otgsb','hiuao','brzjd','qnyxd'],[4]), (['gsbrk','otgsb','hiuao','brzjd'],[4]),(['gsbrk','otgsb','hiuao'],[4]),(['simcr','kcrjt','qdbnz'],[3,5])]:
 print(s,list(possibilities(s,k))[:3],len(list(possibilities(s,k))))
