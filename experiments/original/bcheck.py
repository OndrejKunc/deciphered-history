from check import *
bernkey=parse(next(l for l in open('bernres') if '17:5,15,7,0,4' in l))
bp=p.replace('slovvlady','vlady').replace('spomenutychceskych','spomenutych')
if __name__=='__main__':
 for n,k,t in [(411,bernkey,bp),(415,keys,target)]:
  print(n, k)
  print(decode(ct(n),k))
  print(t)
  for i,(l,r) in enumerate(zip(decode(ct(n),k),t)):
   if l!=r:
    j=mapping(len(t),k).index(i);z=j+5*(j>=40)
    print(i+1,l,r,z+1,z//5+1,z%5+1,open(str(n)).read().split()[z//5])
  for a in k:print(' '.join(str(a.index(j)+1) for j in range(len(a))))
