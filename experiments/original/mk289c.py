from fix419 import *
from itertools import product
c=ct(289,7).replace('aniye','eniye')
s='polyakovixminnarobrmaponukyzberlinaxpoichpreskumaniasizadvatyzdnepojdedoberlinadelegaciaxprejednajvecsboerlomtakabyonnatelpoziadaniesasisielsnasoudelegaciouvberline'
diff(c,s)
with open("t289c","w") as f:
 for a in [0,1,2,3,4,5,6,-1,-2,-3,-4,-5,-6,-7,-8,-9,-10,7,8]:
  t=('?'*a+s if a>=0 else s[-a:])[:170].ljust(170,'?')
  print(t,c,file=f)
with open("t289s","w") as f:
 for w in [(17,19,20),(18,19,20),(19,18,17),(21,19,18),(20,19,18),(20,17,19),(16,19,20),(19,20,21),(19,21,17)]:
  for i in range(10):
   u=s.ljust(170,'x')
   a,k=control(w,i,u,1,2)
   print(u,a,file=f)
