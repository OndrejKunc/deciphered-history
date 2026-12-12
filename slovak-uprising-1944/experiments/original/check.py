from gen import *
import re
def parse(x):
 return [list(map(int,t.rstrip(',').split(','))) for t in re.findall(r':([\d,]+)',x)]
keys=parse(open('s1').read().splitlines()[-4])
def mapping(n,ks):
 s=list(range(n))
 for k in ks: s=[v for j in k for v in s[j::len(k)]]
 return s
def decode(d,ks):
 dst=['?']*len(d)
 for i,c in zip(mapping(len(d),ks),d):dst[i]=c
 return ''.join(dst)
target=P.replace('spomenutych','uvedenych')+'xx'
if __name__=='__main__':
 print(keys)
 print(decode(ct(),keys))
 print(target)
 for i,(l,r) in enumerate(zip(decode(ct(),keys),target)):
  if l!=r:
   j=mapping(280,keys).index(i);z=j+5*(j>=40)
   print(i+1,l,r,z+1,z//5+1,z%5+1,open('415').read().split()[z//5])
