from mkrep import *
with open('rept289c','w') as out:
 print(c,21,20,19,2,file=out)
 for n in range(0,30):
  for m in ['poziadanie','oziadanie','ziadanie','pozianie','?'*8,'?'*9,'?'*10]:
   for end in ['','x','xx','xxx','xxxx','stop']:
    origin='?'*n+t[n:126]+m+'sasisielsnasoudelegaciouvberline'+end
    if len(origin)<=170:print(origin,file=out)
