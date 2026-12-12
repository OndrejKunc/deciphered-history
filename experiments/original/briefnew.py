from bothsol import *
from pathlib import Path
import json
L=Path('mzv-1944/long')
data={}
for num,x,kk,txt,read in [('80263',410,BKEY,B,T),('80267',414,SKEY,S,U)]:
 d=dict(orders=rk(kk),literal=txt,edited=read)
 d['edits']={i+1:l+r for i,(l,r) in enumerate(zip(txt,read)) if l!=r}
 data[num]=d
 print(num,d['edits'])
 print('pokracujem',txt[-10:])
 for sample in ['benes','tenes','informuj','pokracujem','zaskodnickehnutie','obnoveniecsr','samostatnym']:
  if sample not in txt:continue
  start=txt.index(sample)
  pos=[mapping(len(txt),kk).index(i) for i in range(start,start+len(sample))]
  print(sample,[j+1+5*(j>=40) for j in pos])
data['75211']=dict(orders=rk(k),literal=decode(ct(289,7).replace('aniye','eniye'),k))
(L/'readings.json').write_text(json.dumps(data,indent=2).replace('"orders"', '"ranks"')+'\n')
