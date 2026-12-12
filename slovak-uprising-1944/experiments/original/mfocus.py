from prep42 import *
import itertools
for n,w,gap,base in [(421,w1,5,w2),(408,b[:b.index('rumunsku')],4,b[b.index('rumunsku'):].replace('afinsku','finsku'))]:
 txt=[]
 for m in [1,0]:
  s=w+'x'*m+base
  if n==421:txt.extend([s,w.replace('abysi','xabysi')+'x'*m+base,w.replace('niet','xniet')+'x'*m+base])
  if n==408:txt.extend([s,s.replace('bulhar','xbulhar'),s.replace('finsku','xfinsku'),s.replace('finsku','xfinsku').replace('bulhar','xbulhar')])
 with open('foc'+str(n),'w') as f:
  for t in dict.fromkeys(txt):print(t.ljust(len(ct(n)),'x'),ct(n),file=f)
