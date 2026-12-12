from collections import Counter as C
import string
p="naslovenskunietvobeccslaleboceskychvojsksulentlupyzaskodnikovazavedenislovaciktorymceskiagentinahovorilizeideopovstanieakopomstuzazavrazdenieprezidentatisuazatknutieslovvladyvsetkoobyvatelstvoslovenskaokremspomenutychceskychagentovjezasamostatnostocistenieslovenskasadokoncuje"
b="poziadajspolkovusvajciarskuvladuoprevzatieochranyslovenskychzaujmovvrumunskubulharskuafinsku"
def get(n):return ''.join(open(str(n)).read().lower().split())
def diff(a,b):
 print(len(a),len(b),''.join(sorted((C(a)-C(b)).elements())),''.join(sorted((C(b)-C(a)).elements())))
if __name__=='__main__':
 for i,n in [(1,None),(3,411),(5,415)]:
  a=''.join(c*int(k) for c,k in zip(string.ascii_lowercase,open('ref').read().splitlines()[i].split(',')[4:]))
  diff(get(n) if n else p,a)
  if n:diff(get(n),p)
 diff(get(408),b)
 print(p,len(p))
