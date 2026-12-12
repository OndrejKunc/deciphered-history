from mk289c import *
from itertools import product
L={}
for a,x1,x2,x3,x4,x5,x6 in product(['polyakovix','polyakovi','polyakovixx','polyakovistop','polyakovixstop','polyakovixxx','polyakovixxxx','polyakovixxxxx','polyakovixxxxxx','polyakovixxxxxxx','polyakovixxxxxxxx','polyakovixxxxxxxxx','polyakovixxxxxxxxxx','polyakovixxxxxxxxxxx','polyakovixxxxxxxxxxxx','polyakovixxxxxxxxxxxxx','polyakovixxxxxxxxxxxxxx','polyakovixxxxxxxxxxxxxxx','polyakovixxxxxxxxxxxxxxxx','polyakovixxxxxxxxxxxxxxxxx'], ['minnarobr','minxnarxobrx','minnarobrx','minxnarxobr','minxnarobr','minnarxobr','minnarxobrx','minxnarobrx'],['x','','xx','stop'],['x','','xx','stop'],['x',''],['x','','xx','stop'],['x','']):
 ss=a+x1+'maponukyzberlina'+x2+'poichpreskumaniasizadvatyzdnepojdedoberlinadelegacia'+x3+'prejednajvecsboerlomtak'+x4+'abyonnatel'+x5+'poziadanie'+x6+'sasisielsnasoudelegaciouvberline'
 if len(ss)>171:continue
 r=ss[:170].ljust(170,'x')
 d=sum((C(r)-C(c)).values())+.36*(abs(len(ss)-168))+.8*(x4=='x')+1.4*(x6=='x')+.25*(x2!='x')+.3*(x3!='x')+.2*(a!='polyakovix')+.5*('stop' in ss)
 L[r]=min(d,L.get(r,999))
seen=set()
with open('t289j','w') as f:
 for x in sorted(L,key=L.get):
  k=tuple(x.index(t) for t in ['poich','prejednaj','poziadan','sasisiel'])
  if k not in seen:
   print(x,c,L[x],file=f)
   seen.add(k)
print(len(seen))
