from gen import *
w=open('p419').read().lower().strip().replace('bojazlive','bezhlave')
def form(q):return ''.join(c for c in q if c.isalpha())
def build(num,stop='x',sr='zprava'):
 return form(w.replace('jedna stvrtina',num).replace('.',stop).replace('zprava',sr))
if __name__=='__main__':
 for num in ['jedna stvrtina','jedna stvrt','stvrtina','stvrt','jednalomenostyri','jedna stvrtinax']:
  for x in ['x','']:
   r=build(num,x)
   diff(r,ct(419))
 for n in (410,411,414,415,419):print(n,sorted(C(ct(n)).items()))
