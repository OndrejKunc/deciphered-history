from bcheck import *
from prep419 import *
from itertools import combinations
full=build('jedna stvrtina')+'x'
def opt(ks):
 def metric(u):return sum(x==y for x,y in zip(full,decode(ct(419),u)))
 while True:
  base=best=metric(ks)
  for v,k in enumerate(ks):
   for i,j in combinations(range(len(k)),2):
    k[i],k[j]=k[j],k[i]
    r=metric(ks)
    if r>best:best=r; m=(v,i,j)
    k[i],k[j]=k[j],k[i]
  if base==best: break
  v,i,j=m;k=ks[v];k[i],k[j]=k[j],k[i]
  print(m,best)
 return ks
ks419=opt(parse(open('out385').read().splitlines()[-4]))
if __name__=='__main__':
 print(decode(ct(419),ks419))
 for j in (keys,bernkey,ks419):
  for k in j:
   a=[k.index(i)+1 for i in range(len(k))];i=a.index(1)
   print(a[0],a[i:]+a[:i])
 print(ks419)
 for n in (410,411,414,415,419,408):
  with open('xf'+str(n),'w') as f:
   print(get(n),file=f)
   for k in ks419:print(len(k),*k,file=f)
