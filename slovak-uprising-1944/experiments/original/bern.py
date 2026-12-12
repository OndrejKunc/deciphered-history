from gen import *
# Test omissions within broad sentence blocks.
for src in [p,p.replace("spomenutych","uvedenych")]:
 for k in [220,25,84,150,253,5,45,103,183]:
  print(src[:k]+src[k+len(src)-265:],ct(411))
