from mk414b import *
a,b,e,f=T.split('x')
print(list(map(len,[a,b,e,f])))
hints=[T[:244],T,T.replace('x',''),T.replace('x','',1),T[:141],T[:196],T[:310]]
for pref in ['reutertridsatjedenaugust','reutertridsatjednaaugust','reutertrijednaaugusta','reutertridsatprvehoaugusta','reuters trijednaaugust'.replace(' ',''),'reuterztrijednaaugusta','reuterztrijednaaugust','reutertrijednaaugustahlasi','reutertrijednaosmy','reutertrijednaosmeho','reutertrijednaosem','reutertrijednaosmeho','reutertridsatjedenaugusta','reutertridsatjednaaugusta','reuterzotridsatehoprvehoaugusta']:
 hints.append(T.replace('reutertrijednaaugust',pref)[:247])
for i in [3,1,2,-1,-2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,-3,-4,-5,-6,-7,-8,-9,-10,21,22,23,24,25,26,27,28,29,30,31,32]:
 hints.append(('?'*i+T if i>=0 else T[-i:])[:245])
for i in [20,21,19,18,22,24,23,25,26,27,28,29,30,31,32,33,34,35,36,37,15,16,17,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0,-1,-2,-3,-4]:
 hints.append('?'*(245+i)+e+ 'x'+ f)
 hints.append('?'*(245+i)+e)
with open('hint414','w') as f1:
 for t in dict.fromkeys(hints):print(t[:455].ljust(455,'?'),ct(414),file=f1)
