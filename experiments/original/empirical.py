from collections import Counter
import unicodedata
from string import ascii_lowercase
s=''.join(line[9:] for line in open('sk_snk-ud-dev.conllu') if line.startswith('# text = '))
sample=''.join(c for c in unicodedata.normalize("NFD",s.lower()) if c in ascii_lowercase)
def control(n=435,m=455,threshold=46,step=50):
 def windows(l):
  out=[]
  for i in range(0,len(sample)-l+1,step):
   counts=Counter(sample[i:i+l])
   out.append([counts[c] for c in ascii_lowercase])
  return out
 a,b=windows(n),windows(m)
 scores=Counter(sum(abs(x-y) for x,y in zip(s,t)) for i,s in enumerate(a) for j,t in enumerate(b) if i*step+n<=j*step or j*step+m<=i*step)
 print(len(sample),sum(scores.values()),sum(v for k,v in scores.items() if k<=threshold),min(scores),scores.most_common(5))
control()
