from mk414b import *
a,b,e,f=T.split('x')
with open("shift414","w") as out:
 for shift in [4,5,0,1,-1,2,-2,3,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,-3,-4,-5,-6,21,22,23,24,25]:
  left=('?'*(shift+20)+T[20:244]).ljust(455,'?')
  print(left[:455],ct(414),shift,file=out)
with open("last414","w") as out:
 for shift in [20,21,19,22,18,30,31,29,25,24,23,32,28,27,26,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0]:
  left=('?'*(shift+244)+T[244:424]).ljust(455,'?')
  print(left[:455],ct(414),shift,file=out)
with open("both414","w") as out:
 for i in [4,5,0,1,-1,2,-2,3,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,-3,-4,-5,-6,21,22,23,24,25]:
  for j in [20,19,21,22,18,30,31,29]:
   print(('?'*(i+20)+T[20:185]).ljust(j+244,'?')+T[244:424].ljust(455-j-244,'?'),ct(414),i,j,file=out)
