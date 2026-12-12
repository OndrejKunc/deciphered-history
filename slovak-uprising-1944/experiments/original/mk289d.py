from mk289c import *
with open('t289d','w') as f:
 for i,j,z in product([0,2,3,1,-1,4,5,-2,-3,-5,-7,-9,-10,6,7,8],[0,1,-1,2,-2,3,4,5,-3,-4,-5,-6],['','x']):
  t=s.split('prejednaj')[0]
  prefix=('?'*i+t if i>=0 else t[-i:])
  r='prejednajvecsboerlomtak'+z+'abyonnatelpoziadaniesasisielsnasoudelegaciouvberline'
  v=(prefix+'?'*j+r if j>=0 else prefix[:j]+r)[:170].ljust(170,'?')
  print(v,c,file=f)
