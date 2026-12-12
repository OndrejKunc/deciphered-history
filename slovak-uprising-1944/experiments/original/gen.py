from prep import *
import random,sys
def enc(s,k):
 return ''.join(s[j::len(k)] for j in k)
def control(ws,seed,pt,kind=1,a=7):
 rng=random.Random(seed)
 s=pt
 keys=[]
 for w in ws:
  k=list(range(w));rng.shuffle(k)
  if kind:
   i=k.index(0); k[i],k[a-1]=k[a-1],k[i]
   a+=kind-1
  keys.append(k)
  s=enc(s,k)
 return s,keys
P=p.replace('sulent','xsulent').replace('vsetko','xvsetko').replace('ocisten','xocisten')+'x'
def ct(n=415,ind=9):
 s=get(n)
 return s[:5*(ind-1)]+s[5*ind:]
if __name__=='__main__':
 if len(sys.argv)>1:
  w1,w2,w3,seed,errors,kind,a=map(int,sys.argv[1:]);s,K=control([w1,w2,w3],seed,P,kind,a)
  ss=list(s)
  random.Random(seed+1).shuffle(ss)
  for i in random.Random(seed+2).sample(range(len(P)),errors):s=s[:i]+ss[i]+s[i+1:]
  print(P,s,*sum(K,[]))
 else: print(P,ct())
