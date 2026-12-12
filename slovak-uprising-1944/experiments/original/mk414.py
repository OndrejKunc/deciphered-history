from apply289 import *
B=open("bernsol").read()
T='reutertrijednaaugusthlasicslvladalondynziadalapomocspojencovprecsljednotkynaslovenskuazeceskevojskanaslovenskusuvspojeniscsllondynskouvladouxinformujdomacichcinitelovacudzichzastupcovzeobnoveniecsrn emaskorozastancovaninastraneanglosasaniruskejxbenesabydokazalzeslovnarodniejespokojnysosvojimsamostatnymstatomoktorehoprosperiteajspojencimajupresnezpravymuselsvojimiagentmibezpodmienecnovyvolatunaszaskodnickehnutiezaobnovucsrxpokracujem'.replace(' ','')
if __name__=='__main__':
 print(T,len(T));print(B,len(B));print([(i+1,a,c) for i,(a,c) in enumerate(zip(B,T)) if a!=c]);diff(ct(414),T)
 open("ts","w").write(T)
