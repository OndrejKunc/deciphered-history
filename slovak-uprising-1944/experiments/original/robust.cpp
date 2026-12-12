#define main firstmain
#include "trylong.cpp"
#undef main
double r2[27][27],r3[27][27][27];
void init(){
 train();
 double total=accumulate(uni,uni+26,0.);
 for(int a=0;a<26;a++)for(int b=0;b<26;b++){
  double p=(uni[a]+15)/total,q=(uni[b]+15)/total;
  r2[a][b]=log(.35+.65*di[26*a+b]/(total*p*q));
  for(int c=0;c<26;c++) {
   double r=(uni[c]+15)/total;
   r3[a][b][c]=log(.25+.55*tr[(26*a+b)*26+c]/(total*p*q*r)+.1*(di[26*a+b]/(total*p*q)+di[26*b+c]/(total*q*r)));
  }
 }
}
double sc(const char*s,int i){
 return r3[(int)s[i-1]][(int)s[i]][(int)s[i+1]];
}
struct Best{
 double val=-1e9;string t,desc;
 void upd(double score,char *z,int n,int pos,int delta,int u,int m,int k,int *p,int cut=0){
  if (score>val){
   val=score;
   ostringstream str;str<<p[0]<<p[1]<<p[2]<<" rot "<<u+1<<" "<<m+1<<" "<<k+1<<" len "<<n<<" offset "<<delta<<" pos "<<pos<<" cut "<<cut;
   desc=str.str();t=string(z,n);for(char& x:t)x=x==26?'?':x+97;
  }
 }
 void output(){cout<<val<<" "<<desc<<"\n"<<t<<endl;}
};
void gen(Key &ky,int *a,int *b,int n,int off){
 int i=0;
 for(int k=0;k<ky.n;k++){
  int x=(ky.k[k]-ky.k[off]+ky.n)%ky.n;
  for(int j=x;j<n;j+=ky.n)b[j]=a[i++];
 }
}
int robustmain(int argc,char**argv){
 init();string orig;cin>>orig;
 Key keys[3];for(auto& t:keys){cin>>t.n;for(int i=0;i<t.n;i++)cin>>t.k[i];}
 int bound=atoi(argv[1]);int mode=atoi(argv[2]);
 string s=orig;s.erase(40,5);int N=s.size();for(char& x:s)x-=97;
 vector<array<int,4>> jobs;
 for(int delta=-bound;delta<=bound;delta++){
 if(abs(delta)>5&&delta%5)continue;
 int p[]={0,1,2};
 do{jobs.push_back({delta,p[0],p[1],p[2]});}while(next_permutation(p,p+3));
 }
 Best best;vector<Best> all(jobs.size());
 #pragma omp parallel for schedule(dynamic)
 for(int h=0;h<jobs.size();h++){
  auto job=jobs[h];int delta=job[0],n=N+delta,*p=&job[1];Best &hi=all[h];
  auto&a=keys[p[0]],&b=keys[p[1]],&c=keys[p[2]];
  int seq[512],x[512],y[512],map[512],src[512]; char t[520],*z=t+2;
  for(int i=0;i<n;i++)seq[i]=i;
  memset(t,26,sizeof(t));
  for(int k=0;k<c.n;k++){
   gen(c,seq,x,n,k);
   for(int m=0;m<b.n;m++){
    if(mode==1&&m!=k)continue;
    gen(b,x,y,n,m);
    for(int u=0;u<a.n;u++){
     if(mode==1&&u!=k)continue;
     gen(a,y,map,n,u);
     for(int i=0;i<n;i++)src[map[i]]=i;
     if(!delta){
      for(int i=0;i<n;i++)z[i]=s[map[i]];
      double sum=0;for(int i=0;i<n;i++)sum+=sc(z,i);
      hi.upd(sum,z,n,0,delta,u,m,k,p);
      continue;
     }
     for(int i=0;i<n;i++)z[i]=map[i]<delta?26:s[map[i]-delta];
     double sum=0;for(int i=0;i<n;i++)sum+=sc(z,i);
     hi.upd(sum,z,n,0,delta,u,m,k,p);
     auto change=[&](int i,char d){
       int j=src[i];
       sum-=sc(z,j-1)+sc(z,j)+sc(z,j+1);z[j]=d;sum+=sc(z,j-1)+sc(z,j)+sc(z,j+1);
     };
     for(int i=0;i<min(n,N);i++){
      change(i,s[i]);if(delta>0)change(i+delta,26);
      hi.upd(sum,z,n,i+1,delta,u,m,k,p);
     }
    }
   }
  }
  #pragma omp critical
  {if(hi.val>best.val){best=hi;best.output();}}
 }
}
