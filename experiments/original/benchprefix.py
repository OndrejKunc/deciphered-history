from fix419 import *
from pathlib import Path
import sys
sys.path.insert(0,'mzv-1944/long')
from analyze import language_sample
corpus=language_sample(Path('sk_snk-ud-dev.conllu'))
for n,widths in [(435,[17,19,20]),(455,[18,19,20])]:
 with open(f'tc{n}','w') as f,open(f'tt{n}','w') as tt:
  for i in range(25):
   pt=corpus[i*1717:i*1717+n]
   d,k=control(widths,143+i,pt,kind=1,a=7)
   for e in [0,9]:
    rng=random.Random(i*171+e)
    for j in rng.sample(range(n),e):d=d[:j]+rng.choice(pt)+d[j+1:]
    for l in [60,85,110,135,160,185,210,235,260,300,340,380,420]:
     print(pt[:l].ljust(n,'?'),d,file=f)
     print(pt,file=tt)
