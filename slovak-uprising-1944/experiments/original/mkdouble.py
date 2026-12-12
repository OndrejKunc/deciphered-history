s=open('ffvar.hpp').read().replace('void pass(const Msg','double other[W][W]={};\n void pass(const Msg').replace('z.lkw=log(val);','z.lkw=log(val)+other[z.k][z.j];')
open("fd.hpp","w").write(s)
s=open('ff170.cpp').read().replace('ff170.hpp','fd.hpp')
s=s[:s.index('Result solve(')]
open('d170.cpp','w').write(s)
from mk289c import *
with open('tdbl','w') as f:
 for a in open('t289c').readlines()[:14]+open('t289e').readlines()[1:6]:
  for beg in [b.replace('afinsku','finsku'),b,b.replace('ubulharsku','uxbulharsku').replace('afinsku','xfinsku')]:
   print(*a.split()[:2],beg.ljust(95,'x'),ct(408),file=f)
