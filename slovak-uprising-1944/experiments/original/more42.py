from prep42 import *
from itertools import product
for n,w,gap,base in [(421,w1,5,w2),(408,b[:b.index('rumunsku')],4,b[b.index('rumunsku'):].replace('afinsku','finsku'))]:
 txt=[]
 for m in range(0,5):
  for initial in range(0,gap-m+1):
   for last in range(0,3):
    s='x'*initial+w+'x'*m+base
    if n==408:s=s.replace('bulhar','x'*last+'bulhar')
    if n==421:s=s.replace('niet','x'*last+'niet')
    if len(s)<=len(ct(n)):txt.append(s.ljust(len(ct(n)),'x'))
 with open('mx'+str(n),'w') as f:
  for t in dict.fromkeys(txt):print(t,ct(n),file=f)
