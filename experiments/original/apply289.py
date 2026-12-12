from fix419 import *
k=parse(next(l for l in open('o289n') if '21:6,0,12' in l))
def rot(k,a):return [[(j-q[a-1])%len(q) for j in q] for q in k]
if __name__=="__main__":
 print(k)
 for a in range(1,20):
  kk=rot(k,a)
  print(a,decode(ct(410),kk)[:105])
