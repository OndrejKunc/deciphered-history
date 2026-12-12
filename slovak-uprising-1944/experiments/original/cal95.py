from gen import *
s=b.replace('afinsku','finsku')+'xxxx'
for i in range(60):
 w=[[17,19,20],[18,19,20],[19,19,20],[20,19,20],[16,19,20],[21,19,20]][i%6]
 t,k=control(w,i,s,kind=1,a=2)
 print(s,t,*w)
