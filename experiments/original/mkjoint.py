from fix419 import *
with open('matchinput','w') as f:
 print(9,file=f)
 for k in keys+bernkey+third:print(len(k),*k,file=f)
 for a,b in [(411,415),(410,414)]:print(ct(a),ct(b),file=f)
