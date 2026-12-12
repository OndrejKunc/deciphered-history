from mk289c import *
from itertools import product
from random import Random
r=Random(1943)
regions = (0,20,36,53,66,79,89,106,123,133,145,164)
print([s[i:j] for i,j in zip(regions,regions[1:])])
d={}
for i in range(60000):
 init=r.choices([0,1,2,3,4,-1,-2,-3,5,6,-4,-5,-6,-7,-8,-9,-10],[18,6,6,6,4,8,2,1,2,2,1,1,1,1,1,1,2])[0]
 final=r.choice([2,3,4,5,6])
 dx=[init]*11
 for j in range(1,11):
  dx[j]=dx[j-1]+r.choices([0,-1,1,2,3,-2,4,5],[80,9,10,3,3,2,2,1])[0]
 if abs(dx[9]-final)>4:continue
 dx[9]=dx[10]=final
 if r.random()<.6:dx[8]=final
 v=['?']*170
 for j,(a,b) in enumerate(zip(regions,regions[1:])):
  if j==0 and init!=0:continue
  for k in range(a,b): 
   if 0<=k+dx[j]<170:v[k+dx[j]]=s[k]
 for k in range(164+final,170):v[k]='x'
 d[''.join(v)]=d.get(''.join(v),0)+1
pool=sorted(d,key=lambda k:-d[k])
print(len(pool))
import numpy as np
x=np.array([list(k.encode()) for k in pool],dtype=np.uint8)
weight=np.array([d[k]**.45 for k in pool])
with open('t289m','w') as f:
 for i in range(900):
  j=np.argmax(weight)
  print(pool[j],c,file=f)
  dist=((x!=x[j])&(x!=63)&(x[j]!=63)).sum(axis=1)
  weight*=np.clip((dist-12)/32,0.,1.)
  if not np.any(weight):break
