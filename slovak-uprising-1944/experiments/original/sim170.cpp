#include "ff170.hpp"
#include <omp.h>
float fpower;
struct Result{
 int matches=-1;string pt,ct,decrypted; vector<int> keys[3];int alignment,step;double confidence;
 void print(){
  cout<<matches<<" "<<confidence<<" "<<alignment<<" "<<step<<" ";
  for(auto &k:keys){cout<<k.size()<<":";for(int a:k)cout<<a<<",";cout<<" ";}
  cout<<"\n"<<pt<<"\n"<<ct<<"\n"<<decrypted<<endl;
 }
};
vector<int> recover(Layer&l){
 vector<int> res(l.w,-1);int bits=0;
 for(int k=0;k<l.w;k++){
  int a=-1,b=-1;double best=-1;
  for(int i=0;i<l.w;i++)if(res[i]<0)for(int j=0;j<l.w;j++)if(!(bits>>j&1)&&l.prob[i][j]>best)best=l.prob[i][j],a=i,b=j;
  if(a<0)return {}; res[a]=b;bits|=1<<b;
 }
 return res;
}
string dec(const string&s,const vector<int>&k){string r=s;int i=0;for(int j:k)for(int p=j;p<N;p+=k.size())r[p]=s[i++];return r;}
Result solve(const string&pt,const string&ct,int w1,int w2,int w3,int align,int step,F power,F err,F alpha,int reps,int nit){
 F sm[L]={};
 for(char a:ct)sm[a-'a']++;
 for(char a:pt)if(a!='?')sm[a-'a']++;
 for(int i=0;i<L;i++)proportional[i]=powf(.05*(2*N+2.6)/(sm[i]+.1),fpower);
 Layer l[3];int w[]={w1,w2,w3};
 for(int d=0;d<3;d++)l[d].setup(w[d],align==0?-1:(align-1+d*step+w[d])%w[d]);
 Msg m[6]; for(int i=0;i<6;i++)m[i].init(i>2?ct:pt,(i==0||i==5)?0:1);
 Result best;
 for(int i=0;i<reps;i++){
  l[0].pass(m[0],m[2],nullptr,m+1,power,err,alpha,nit);
  l[2].pass(m[3],m[5],m+4,nullptr,power,err,alpha,nit);
  l[1].pass(m[1],m[4],m+2,m+3,power,err,alpha,nit);
  double conf=0;
  for(auto& d:l)for(int j=0;j<d.w;j++)conf+=*max_element(d.prob[j],d.prob[j]+d.w);
  if(conf>25||i==reps-1){
   string s=ct;Result a;a.confidence=conf;a.alignment=align;a.step=step;
   for(int d=2;d>=0;d--){a.keys[d]=recover(l[d]);if(a.keys[d].empty())return best;s=dec(s,a.keys[d]);}
   a.matches=0;for(int i=0;i<N;i++)a.matches+=pt[i]==s[i];
   if(a.matches>best.matches){a.decrypted=s;a.pt=pt;a.ct=ct;best=a;}
   if(a.matches>N-25&&conf>w1+w2+w3-.8)break;
  }
 }
 return best;
}
int main(int argc,char**argv){
 fpower=atof(argv[11]);vector<pair<string,string>> cases;string p,c;
 while(cin>>p>>c){string tmp;getline(cin,tmp);assert(p.size()==N&&c.size()==N);cases.push_back({p,c});}
 int lo=atoi(argv[1]),hi=atoi(argv[2]),a0=atoi(argv[3]),a1=atoi(argv[4]),st=atoi(argv[5]);F power=atof(argv[6]),err=atof(argv[7]),alpha=atof(argv[8]);int reps=atoi(argv[9]),nit=atoi(argv[10]);int best=0;
 vector<array<int,5>> jobs;
int aw[][3]={{17,19,20},{18,19,20},{19,18,17},{21,19,18},{20,19,18},{20,17,19},{16,19,20},{19,20,21},{19,21,17}};
 for(int i=0;i<cases.size();i++)for(int x=lo;x<=hi;x++)for(int y=lo;y<=hi;y++)for(int z=lo;z<=hi;z++)if(x==aw[i/10][0]&&y==aw[i/10][1]&&z==aw[i/10][2])for(int a=a0;a<=min(a1,min({x,y,z}));a++)jobs.push_back({i,x,y,z,a});
 cerr<<jobs.size()<<" jobs"<<endl;
 #pragma omp parallel for schedule(dynamic,4)
 for(int k=0;k<jobs.size();k++){
  auto [i,x,y,z,a]=jobs[k];auto &[pt,ct]=cases[i];auto r=solve(pt,ct,x,y,z,a,st,power,err,alpha,reps,nit);
  #pragma omp critical
  {if(r.matches>best||r.matches>N*.7){cout<<k<<" "<<i<<" ";r.print();best=max(best,r.matches);}}
 }
}
