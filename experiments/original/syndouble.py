from gen import *
s=get(410)
pt=P+open('slovak').read()[:435-len(P)]
ctext,k=control([17,19],20,pt,kind=1,a=4)
print(ctext[:40]+'abcde'+ctext[40:])
for t in open('410k').read().splitlines()[1:]:print(t)
