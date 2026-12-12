from mk414 import *
T=T.replace('anglosas','anglousa')
if __name__=='__main__':
 print(T);diff(ct(414),T)
 for a in ('ceskoslovenska','ceskoslovenske','ceskoslovenskej','ceskoslovenskeho','ceskoslovenskych','ceskoslovenskov','slovensky','slovenskeho','ceskoslovensku'):
  diff(ct(414),T.replace('csl',a,1))
 for c,n in [(410,'bern'),(289,'bern43')]:
  key=rot(k,3 if c==410 else 2)
  s=decode(ct(c,9 if c==410 else 7),key)
  print(s)
  if c==410:
   for i,(l,r) in enumerate(zip(s,T)):
    if l!=r:
     j=mapping(435,key).index(i);z=j+5*(j>=40)
     print(i+1,l,r,z//5+1,z%5+1,open('410').read().split()[z//5])
