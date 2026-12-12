from mk414b import *
SKEY=parse(open('st414c').read().splitlines()[-4])
BKEY=rot(k,3)
S=decode(ct(414),SKEY)
U='reutertrijednaaugusthlasilceskoslovenskavladalondynziadalapomocspojencovprecsljednotkynaslovenskuxzenaslovenskusuceskevojskaazesuvspojeniscsllondynskouvladouxinformujdomacichcinitelovacudzichzastupcovzeobnoveniecsrnemaskorozastancovaninastraneanglousaaniruskejxbenesabydokazalzeslovnarodniejespokojnysosvojimsamostatnymstatomoktorehoprosperiteajspojencimajupresnezpravymuselsvojimiagentemibezpodmienecnevyvolatunaszaskodnickehnutiezaobnoveniecsrpokracujem'
def rk(key):return [[q.index(i)+1 for i in range(len(q))] for q in key]
if __name__=='__main__':
 for c,K,s,t in [(410,BKEY,B,T),(414,SKEY,S,U)]:
  print(len(s),s);print(len(t),t);print(rk(K))
  print(sum(l!=r for l,r in zip(s,t)))
  for i,(l,r) in enumerate(zip(s,t)):
   if l!=r:
    j=mapping(len(t),K).index(i);z=j+5*(j>=40)
    print(i+1,l,r,z//5+1,z%5+1,open(str(c)).read().split()[z//5],s[i-5:i+6])
 print([(i+1,c) for i,c in enumerate(S) if c=='x'])
 print(S.index('tenesaby'),T.index('benesaby'),S.index('agentemi'))
 print(''.join(f'{r} ' for r in rk(k)))
