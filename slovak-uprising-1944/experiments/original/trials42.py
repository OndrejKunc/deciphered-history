from prep42 import *
def gen1():
 for i in [1,0,2]:
  for j in [0,1]:
   for k in [0,1]:
    p=w1.replace('abysi','x'*j+'abysi').replace('niet','x'*k+'niet')+'x'*i+w2
    yield p.ljust(105,'x')
def gen2():
 for a in [q1,q1[2:],q1[9:],q1[2:].replace('suhlase','suhlase'),q1.replace('posuhlase','posuhlas'),q1.replace('posuhlase','posuhlasu'),q1.replace('posuhlase','posuhlas'),q1.replace('posuhlase','suhlasim'),q1.replace('sdelujem','sdelujem')]:
  for i in [1,0,2]:
   for prefix in ['','vase','vasedevatstyri','vasedevatstyrix']:
    t=prefix+a+'x'*i+q2
    if len(t)<124:yield t[:120].ljust(120,'x')
for n,fun in [(421,gen1),(422,gen2)]:
 with open(f'trial{n}','w') as f:
  for t in dict.fromkeys(fun()):print(t,ct(n),file=f)
