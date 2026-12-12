from mk289c import *
from itertools import product
L={}
for initial,mid,end,x1,x2 in product([0,1,2,3,4,-1,-2,-3,5,-5],range(-2,7),range(2,7),[34,53,66,80,96],[106,126,139]):
 if not (initial-2<=mid<=initial+5 and mid-2<=end<=mid+5): continue
 st='?'*170
 st=list(st)
 for u,v,offset in [(0,x1,initial),(x1,x2,mid),(x2,len(s),end)]:
  for i in range(u,v):
   j=i+offset
   if 0<=j<170:st[j]=s[i]
 for i in range(len(s)+end,170):st[i]='x'
 st=''.join(st)
 score=abs(initial)*.8+abs(mid-2)*.3+abs(end-4)*.35+abs(x1-65)*.02+abs(x2-120)*.02+sum((C(st.replace('?',''))-C(c)).values())*.25
 L[st]=min(score,L.get(st,999))
with open('t289g','w') as f:
 for x in sorted(L,key=L.get):print(x,c,L[x],file=f)
