from gen import *
w1='vztahysakonsolidujunietprekazokabysivydalbulletin'
w2='trebasavsakpridrziavatpolitickychzavazkovnashostatu'
q1='posuhlasesdelujemzvlastnehopoverencapolitickehoposlatsomnezamyslal'
q2='hospodarskehopoverencaposlemaktovyzadujuzaujmystatne'
if __name__=='__main__':
 for i,s in [(421,w1+w2),(422,q1+q2)]:
  print(s);diff(s,ct(i));print(C(ct(i))-C(s),C(s)-C(ct(i)))
