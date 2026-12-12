from gen import *
s=ct(408)
seen=set()
for v in [b.replace('afinsku','finsku'),b,b.replace('afinsku','xfinsku'),b.replace('ubulharsku','uxbulharsku'),b.replace('ubulharsku','uxbulharsku').replace('afinsku','xfinsku'),b.replace('ubulharsku','uxbulharsku').replace('afinsku','finsku')]+[b[:i]+b[i+1:] for i,ch in enumerate(b) if ch=='a']+[b[:i]+'x'+b[i+1:] for i,ch in enumerate(b) if ch=='a']:
 if v in seen:continue
 seen.add(v);print(v.ljust(95,'x'),s)
