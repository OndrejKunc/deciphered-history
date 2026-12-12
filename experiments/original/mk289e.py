from mk289c import *
with open('t289e','w') as f:
 for i,j,z in [(0,0,0),(0,0,1),(0,0,2),(0,0,3),(0,0,4),(1,0,0),(2,0,0),(3,0,0),(4,0,0),(-1,0,0),(0,-1,0),(0,1,0),(0,3,0),(0,4,0),(3,1,1)]:
  t=s.replace('polyakovi','polyakovi'+'x'*max(i,0)).replace('minnarobr','minnarobr' if i>=0 else 'minnarob').replace('delegaciax','delegacia'+'x'*(1+j)).replace('telpoziadanie','tel'+'?'*z+'poziadanie')
  print(t[:170].ljust(170,'?'),c,file=f)
