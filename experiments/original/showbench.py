from collections import defaultdict
from pathlib import Path
for n in 435,455:
 target=open('tt'+str(n)).read().splitlines()
 for k in ('0','.45','1'):
  p=Path('bout'+str(n)+k)
  if not p.exists():continue
  rows=p.read_text().splitlines()
  D=defaultdict(list)
  for j in range(0,len(rows)-3,4):
   i=int(rows[j].split()[1]);l=len(rows[j+1].rstrip('?'));e=(i//13)%2
   D[l,e].append(sum(c!=d for c,d in zip(rows[j+3],target[i])))
  print(n,k,len(rows))
  for e in [0,1]:
   print('noise',e,[(l,sum(z<=15 for z in v))for (l,x),v in sorted(D.items()) if x==e])
