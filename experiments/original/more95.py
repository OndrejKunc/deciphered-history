from gen import *
s=ct(408)
for beg in ['poziadajspolkovusvajciarskuvladuoprevzatieochranyslovenskychzaujmovv','poziadajsvajciarspolkovuvladuoprevzatieochranyslovenskychzaujmovv', 'poziadajsvajciarskuspolkovuvladuoprevzatieochranyslovenskychzaujmovv']:
 for mid in ['rumunskuxbulharskuxfinsku','rumunskubulharskufinsku','rumunskubulharskuafinsku','rumunskuxbulharskuafinsku','rumunskubulharskuxfinsku','xrumunskuxbulharskuxfinsku','rumunskuxbulharskufinsku']:
  p=beg+mid
  if len(p)<=95:print(p.ljust(95,'x'),s)
