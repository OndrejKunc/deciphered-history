from check import *
import itertools
def rotate(ks,a):
 return [[(j-k[a-1])%len(k) for j in k] for k in ks]
def score(s):
 return sum(s.count(g) for g in grams)
grams={P[i:i+3] for i in range(len(P)-2)}
if __name__=='__main__':
 for n in (414,411):
  d=ct(n)
  print(len(d))
  for r in sorted([(score(s),a,s) for a in range(1,19) for s in [decode(d,rotate(keys,a))]],reverse=True)[:3]:print(r)
