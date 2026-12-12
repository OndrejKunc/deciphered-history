from fix419 import *
from collections import Counter as C
from itertools import product
c=ct(289,7)
L={}
for start,m,b,t,x,y,z in product(['polyakovix','polyakovi','polyakovixx',''],['minnarobr','minxnarxobr','minxnarxobrx','minnarobrx','mno'],['boerlom','boerlom','boerllom'],['tel','telx','telefonicke','telefonicke'],['x','','stop'],['x','','stop'],['x','']):
 s=start+m+'maponukyzberlina'+x+'poichpreskumaniasizadvatyzdnepojdedoberlinadelegacia'+y+'prejednajvecs'+b+'tak'+z+'abyonna'+t+'poziadaniesasisielsnasoudelegaciouvberline'
 d=sum((C(s)-C(c)).values())+max(0,(170-len(s)-5))*.6
 L[s[:170].ljust(170,'?')]=d
for s,d in sorted(L.items(),key=lambda i:i[1])[:40]: print(s,c,d)
