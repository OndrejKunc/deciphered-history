from bothsol import *
c=ct(289,7).replace('aniye','eniye')
t=decode(c,k)
with open("rept289b","w") as out:
 print(c,21,20,19,2,file=out)
 for origin in [t[:126]+'poziadaniesasisielsnasoudelegaciouvberline',t[:126]+'poziadaniesasisielsnasoudelegaciouvberline'+'xx',t[:126]+'poziadaniesasisielsnasoudelegaciouvberline'.replace('poziadanie','pozianie')+'stop',t[:126]+'poziadaniesasisielsnasoudelegaciouvberline'.replace('poziadanie','pozianie'),'?'*23+t[23:125]+t[126:127]+'oziadaniesasisielsnasoudelegaciouvberlinexxxx',open("o289n").read().splitlines()[-3],t[:126]+'?'*8+'sasisielsnasoudelegaciouvberline',t[:126]+'?'*11+'isielsnasoudelegaciouvberline',t[:126]+'?'*12+'sielsnasoudelegaciouvberlinestop']:
  print(origin,file=out)
with open('rept414b','w') as out:
 print(ct(414),19,18,20,4,file=out)
 for u in [T,B]:
  for n in [424,414,400,390,380,370,360,350,340,330,320,310,300]:print('?'*261+u[244:n],file=out)
