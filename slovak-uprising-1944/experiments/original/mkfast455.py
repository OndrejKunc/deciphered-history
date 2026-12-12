s=open('ff455.cpp').read().replace('if(conf>25||i==reps-1)','if(conf>37||i==reps-1)').replace('r.matches>N*.7','r.matches>88').replace('for(int a=a0;', 'if(x!=y&&y!=z&&x!=z&&abs(x-y)<=2&&abs(z-y)<=2&&abs(x-z)<=4)for(int a=a0;').replace('for(int k=0;k<jobs.size();k++){','for(int k=0;k<jobs.size();k++){if(k%2000==0)cerr<<k<<" "<<jobs.size()<<endl;')
open("fast455.cpp","w").write(s)
