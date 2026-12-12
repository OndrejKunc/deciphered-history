from mk289c import *
for w in [(17,19,20),(18,19,20),(19,18,17),(21,19,18),(20,19,18),(20,17,19),(16,19,20),(19,20,21),(19,21,17)]:
 for i in range(10):
  u=s.ljust(170,'x')
  a,k=control(w,i,u,1,2)
  kerrors=int(sys.argv[1])
  test=list(u)
  for j in random.Random(i).sample(range(170),kerrors):test[j]=random.Random(i*j+42).choice(s)
  print(''.join(test),a)
