#include <bits/stdc++.h>
using namespace std;
constexpr int N=280, W=24, L=32;
using F=float;
struct alignas(64) Dist{
 F d[L];
 F sum()const{F u=0;for(auto a:d)u+=a;return u;}
 F dot(const Dist &x)const{F u=0;for(int l=0;l<L;l++)u+=d[l]*x.d[l];return u;}
 void add(F c, const Dist &x){for(int l=0;l<L;l++)d[l]+=c*x.d[l];}
 void mix(F c, const Dist &x){for(int l=0;l<L;l++)d[l]=d[l]*(1-c)+c*x.d[l];}
 void unit(){F r=1/sum();for(auto &a:d)a*=r;}
};
struct Msg{
 Dist q[N];
 void init(const string &x,F err=0){
  Dist fr={}; for(char c:x)fr.d[c-'a']++; for(int i=0;i<26;i++)fr.d[i]+=.01;fr.unit();
  for(int i=0;i<N;i++){ q[i]=fr; if(err<1){Dist a={};a.d[x[i]-'a']=1; q[i].mix(1-err,a);} }
 }
};
struct Edge{int k,j,start,nl; F lik[24],lkw; double w,post;};
struct Layer{
 int w,h,r; vector<Edge> e; int idx[W+1]; double price[W]={};double prob[W][W];
 void setup(int m,int a=-1,int pins=0,int *key=nullptr){
  w=m;h=N/w;r=N%w;
  for(int k=0;k<w;k++){
   idx[k]=e.size();
   for(int l=max(0,k-w+r);l<=min(k,r);l++)
    for(int j=0;j<w;j++)if((j<r?l<r:k-l<w-r)&&(a<0||((k==a)==(j==0)))&&(!key||((k<pins?key[k]==j: find(key,key+pins,j)==key+pins)))){
     Edge z={k,j,k*h+l,l};e.push_back(z);}
   }idx[w]=e.size();
 }
 void belief(double temp,int iters){
  double mx[W]={};fill(mx,mx+w,-1e20);
  for(auto &z:e)mx[z.k]=max(mx[z.k],z.lkw*temp-price[z.j]);
  for(auto &z:e)z.w=exp(max(-120.,z.lkw*temp-price[z.j]-mx[z.k]));
  for(int it=0;it<iters;it++){
   double a[W+1][W+1]={},b[W+1][W+1]={},col[W]={};
   a[0][0]=1;b[w][r]=1;
   for(auto &z:e)a[z.k+1][z.nl+(z.j<r)]+=a[z.k][z.nl]*z.w;
   for(int i=int(e.size())-1;i>=0;i--){
    auto &z=e[i];double t=z.w*b[z.k+1][z.nl+(z.j<r)];b[z.k][z.nl]+=t;
    z.post=t*a[z.k][z.nl]/a[w][r];col[z.j]+=z.post;
   }
   if(it+1<iters){
    double p[W];
    for(int j=0;j<w;j++){
     double d=log(max(1.e-24,col[j]))*(r?0.65:1);price[j]+=d;p[j]=exp(-d);
    }
    for(auto &z:e)z.w*=p[z.j];
   }
  }
  memset(prob,0,sizeof(prob));for(auto&z:e)prob[z.k][z.j]+=z.post;
 }
 void pass(const Msg &left,const Msg&right,Msg *outL,Msg *outR, F power,F err,F alpha,int iters){
  Msg a={},b={};
  for(auto&z:e){
   int m=h+(z.j<r);
   double val=1;
   for(int i=0;i<m;i++){F f=left.q[z.j+i*w].dot(right.q[z.start+i])+err;
    z.lik[i]=f;val*=f;}
   z.lkw=log(val);
  }
  belief(power,iters);
  for(auto&z:e){
   for(int i=0;i<h+(z.j<r);i++){
    F wt=z.post/z.lik[i];int u=z.j+i*w,v=z.start+i;
    if(outL)a.q[u].add(wt,right.q[v]);
    if(outR)b.q[v].add(wt,left.q[u]);
   }
  }
  for(int j=0;j<N;j++){
   if(outL){a.q[j].unit();outL->q[j].mix(alpha,a.q[j]);}
   if(outR){b.q[j].unit();outR->q[j].mix(alpha,b.q[j]);}
  }
 }
 void report(int *k){
  double s=0,p=0;int yes=0;
  for(int i=0;i<w;i++){
    s+=prob[i][k[i]]; auto it=max_element(prob[i],prob[i]+w);p+=*it;yes+=it-prob[i]==k[i];
  }printf("  %d/%.1f/%.1f",yes,s,p);
 }
};
int main(int argc,char**argv){
 string pt,ct;cin>>pt>>ct;int key[3][W]={};
 Layer l[3];int a=atoi(argv[4]);int pins=atoi(argv[5]); double power=atof(argv[6]);double eps=atof(argv[7]),alpha=atof(argv[8]);
 for(int d=0;d<3;d++){
  int w=atoi(argv[d+1]);for(int i=0;i<w;i++)cin>>key[d][i];l[d].setup(w,a-1,pins,key[d]);
 }
 Msg m[6]; for(int i=0;i<6;i++)m[i].init(i>2?ct:pt,(i==0||i==5)?0:1);
 for(int i=0;i<100;i++){
  l[0].pass(m[0],m[2],nullptr,m+1,power,eps,alpha,6);
  l[2].pass(m[3],m[5],m+4,nullptr,power,eps,alpha,6);
  l[1].pass(m[1],m[4],m+2,m+3,power,eps,alpha,6);
  if(i<5||i%10==9){printf("%3d:",i);for(int d=0;d<3;d++)l[d].report(key[d]);puts("");}
 }
}
