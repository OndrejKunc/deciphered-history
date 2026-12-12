#define main solve_main
#include "solve.cpp"
#undef main
int main(int argc,char**argv){
 string pt,ct;cin>>pt>>ct;
 int cnt=atoi(argv[1]),errs=atoi(argv[2]),mode=atoi(argv[3]);
 F power=atof(argv[4]),err=atof(argv[5]),alpha=atof(argv[6]);int reps=atoi(argv[7]),nit=atoi(argv[8]);
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<cnt;i++){
  mt19937 rng(i+1);int w[3];int a=rng()%16+1;
  string q=pt;
  for(int d=0;d<3;d++){
   int m=w[d]=16+rng()%7; if(argc>9)m=w[d]=atoi(argv[d+9]);
   vector<int> k(m);iota(k.begin(),k.end(),0);shuffle(k.begin(),k.end(),rng);
   iter_swap(k.begin()+a-1,find(k.begin(),k.end(),0));string temp;
   for(int j:k)for(int t=j;t<N;t+=m)temp+=q[t];q=temp;
  }
  for(int j=0;j<errs;j++)q[rng()%N]=pt[rng()%N];
  auto r=solve(pt,q,w[0],w[1],w[2],mode?a:0,0,power,err,alpha,reps,nit);
  #pragma omp critical
  {printf("%d %d %d %d %d %d %.2f\n",i,w[0],w[1],w[2],a,r.matches,r.confidence);}
 }
}
