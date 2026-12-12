from bcheck import *
from prep419 import *
third=parse(open('ob').read().splitlines()[-4])
third[0]=[12,8,0,11,15,1,14,2,13,3,6,17,4,16,5,18,9,7,19,10]
ref=build('jedna stvrtina').replace('cojenieani','coneniani')+'xx'
if __name__=='__main__':
 for i,(l,r) in enumerate(zip(decode(ct(419),third),ref)):
  if l!=r:
   j=mapping(385,third).index(i);z=j+5*(j>=40)
   print(i+1,l,r,z+1,z//5+1,z%5+1,open('419').read().split()[z//5])
 for k in third: print([k.index(i)+1 for i in range(len(k))])
 for n in (410,411,414,415,419,408,413,391):
  with open('xf'+str(n),'w') as f:
   print(get(n),file=f)
   for k in third:print(len(k),*k,file=f)
