from bcheck import *
for n,ks in [(414,keys),(410,bernkey),(411,bernkey),(415,keys)]:
 with open(str(n)+'k','w') as f:
  print(get(n),file=f)
  for k in ks:print(len(k),*k,file=f)
