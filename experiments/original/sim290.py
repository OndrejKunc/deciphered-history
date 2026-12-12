from mk289c import *
from itertools import permutations
with open('sim290in','w') as f:
 for j,w in enumerate(permutations(range(16,23),3)):
  for i in range(10):
   u=s.ljust(170,'x')
   a,k=control(w,i,u,1,2)
   test=list(u)
   for e in random.Random(i).sample(range(170),15):test[e]=random.Random(i*e+42).choice(s)
   print(''.join(test),a,*w,file=f)
