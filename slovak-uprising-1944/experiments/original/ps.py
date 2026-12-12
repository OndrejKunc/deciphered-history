from fix419 import *
for n in (410,414):
 t=ct(n);m=len(t)
 with open('long'+str(m),'w') as f:
  for tx in [ref[:196],ref[197:].rstrip('x'),ref[:196].replace('coneniani','cojenieani').replace('x',''),ref[197:].replace('x','')]:
   for w in [tx.ljust(m,'?'),tx.rjust(m,'?')]:
    print(w,t,file=f)
with open('ctl419','w') as f:
 for i in [125,160,197,245,290,384]:
  print(ref[:i].ljust(385,'?'),ct(419),file=f)
