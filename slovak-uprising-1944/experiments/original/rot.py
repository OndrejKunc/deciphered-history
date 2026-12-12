from transfer import *
import numpy as np
def rotation(s,k):
 return np.array([mapping(len(s),[[(j-k[a])%len(k) for j in k]]) for a in range(len(k))])
def test(n,keys):
 S=get(n);s=ct(n)
 r1,r2,r3=[rotation(s,k).argsort(1) for k in keys]
 lut=np.zeros(26**3,dtype=int)
 def arr(t):return np.frombuffer(t.encode(),'u1').astype('int32')-97
 for i in [P,b,'slovenskoslovenskynarodnemcizahranicievladaotazkapovstanievojenskenemeckepartizaniustredievojskapresovbratislavaoznamtevsetkyslovenskychceskychbolinasichnemeckych']:
  t=arr(i)
  for w in set(t[:-2]*676+t[1:-1]*26+t[2:]):lut[w]+=1
 def dec(a):return ''.join(map(chr,a+97))
 best=[]
 for g in range(1,len(S)//5+1):
  a=arr(ct(n,g))[r3][:,r2][:,:,r1];r=lut[a[:,:,:,:-2]*676+a[:,:,:,1:-1]*26+a[:,:,:,2:]].sum(-1)
  i=np.unravel_index(r.argmax(),r.shape)
  best.append((r[i],g,i,dec(a[i])))
 for x in sorted(best,reverse=True)[:3]:print(x)
if __name__=='__main__':test(414,keys)
