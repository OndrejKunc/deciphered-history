from fix419 import *
from pathlib import Path
import sys
sys.path.insert(0,'mzv-1944/long')
from analyze import language_sample
corpus=language_sample(Path('sk_snk-ud-dev.conllu'))
for x,y in [(410,414),(411,415)]:
 with open(f'inj{x}','w') as f:
  print(corpus,3,file=f)
  for k in bernkey+keys+third:print(len(k),*k,file=f)
  print(ct(x),ct(y),file=f)
