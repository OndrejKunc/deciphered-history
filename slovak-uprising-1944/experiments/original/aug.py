from gen import *
s=ct(388,8)
part=['oznamtepisomnegrebertovizeministerstvoberienavedomiejeholistzodna','tretiehojula','studujucisukromniknemozematdiplomatickypaspretomuhovymentenaobycajny','vovecioslobodeniadalsivyvinzavisiodtohociostanestatocnymalojalnymslovakom','radlinskehopripadcelkominy']
if __name__=='__main__':
 for i in [part[0],''.join(part),''.join(part[2:]),''.join(part[2:4]),''.join(part[:4])]:
  diff(i,s)
 print(C(s))
 print(sorted(C(''.join(part)).items()))
