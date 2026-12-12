s=open('ff170.hpp').read().replace('constexpr int N=170, W','thread_local int N=170;constexpr int M=180,W').replace('q[N]','q[M]')
open('ffvar.hpp','w').write(s)
s=open('ff170.cpp').read().replace('ff170.hpp','ffvar.hpp').replace('assert(p.size()==N&&c.size()==N);','assert(p.size()==c.size());').replace('auto r=solve','N=pt.size();auto r=solve').replace('for(int a=a0;', 'if(x!=y&&y!=z&&x!=z)for(int a=a0;')
open('ffvar.cpp','w').write(s)
from mk289c import *
with open('t289v','w') as f:
 for n in range(169,162,-1):
  for i in [0,1,-1,2,3,-2,4,5]:
   t=('?'*i+s if i>=0 else s[-i:])[:n].ljust(n,'?')
   for k in [0,170-n]:
    print(t,c[k:k+n],file=f)
with open('t289r','w') as f:
 for i in [0,1,-1,2,3,-2,4,5]:
  t=('?'*i+s if i>=0 else s[-i:])[:170].ljust(170,'?')
  for left in [0,30,70,100,130]:
   for end in [60,110,170]:
    if end-left<45:continue
    for step in [-1,1,-5,5]:
     u=c[:left]+c[left:end][step:]+c[left:end][:step]+c[end:]
     print(t,u,file=f)
