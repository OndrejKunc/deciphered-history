from mkjs import *
tx1=decode(ct(411),bernkey)
tx2=decode(ct(415),keys)
def job(start,cut,rho,a,b,ap,bp,x=[17,19,20,4],y=[18,19,20,5]):
 print(start,cut,rho,a,ap or '-',*x,b,bp or '-',*y)
for l in [0,45,65,75,85,90,95,100,105,110,115,119,135,150]:
 for weight in [0,.5,.75,.9]:
  job(1,165,weight,ct(411),ct(415),p[:l],P[:l+1] if l else '')
