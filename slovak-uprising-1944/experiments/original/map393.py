from fix419 import *
k=[[(j-r[1])%len(r) for j in r] for r in bernkey]
for f in [393,'393b']:
 s=ct(f,8);pos=mapping(len(s),k)
 print(f,decode(s,k))
 if f==393:continue
 for m in range(0,len(s),10):
  print(' '.join(f'{i+1}:{s[p]}{p//5+1+(p>=35)}.{p%5+1}' for i,p in sorted(enumerate(pos),key=lambda e:e[1])[m:m+10]))
print(k)
