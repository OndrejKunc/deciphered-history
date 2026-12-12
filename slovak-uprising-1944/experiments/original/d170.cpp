#include "fd.hpp"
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
struct Problem{string p[2],c[2];};
Result solve(const Problem&g,int w1,int w2,int w3,int align,F coupling,F err,F alpha,int reps,int nit){
 F sm[L]={};
 for(auto &ct:g.c)for(char a:ct)sm[a-'a']++;
 for(auto &pt:g.p)for(char a:pt)if(a!='?')sm[a-'a']++;
 for(int i=0;i<L;i++)proportional[i]=powf(.05*(2*265+2.6)/(sm[i]+.1),fpower);
 Layer ll[2][3];int w[]={w1,w2,w3};
 Msg mm[2][6];
 for(int t=0;t<2;t++){
  N=g.p[t].size();for(int d=0;d<3;d++)ll[t][d].setup(w[d],align-1);
  for(int i=0;i<6;i++)mm[t][i].init(i>2?g.c[t]:g.p[t],(i==0||i==5)?0:1);
 }
 Result best;
 for(int i=0;i<reps;i++)for(int t=0;t<2;t++){
  N=g.p[t].size();auto &l=ll[t];auto &m=mm[t];
  l[0].pass(m[0],m[2],nullptr,m+1,1,err,alpha,nit);
  l[2].pass(m[3],m[5],m+4,nullptr,1,err,alpha,nit);
  l[1].pass(m[1],m[4],m+2,m+3,1,err,alpha,nit);
  double conf=0;
  for(int d=0;d<3;d++){
   for(int j=0;j<w[d];j++){
    conf+=*max_element(l[d].prob[j],l[d].prob[j]+w[d]);
    for(int k=0;k<w[d];k++){
     double own=log(.0001+l[d].prob[j][k]*w[d])-l[d].other[j][k];
     ll[1-t][d].other[j][k]=.4*ll[1-t][d].other[j][k]+.6*coupling*clamp(own,-4.,4.);
    }
   }
  }
  if(conf>33||i==reps-1){
   Result a;a.confidence=conf;a.alignment=align;a.step=t;
   for(int d=2;d>=0;d--){a.keys[d]=recover(l[d]);if(a.keys[d].empty())return best;}
   a.matches=0;
   for(int j=0;j<2;j++){
    string s=g.c[j];N=s.size();for(int d=2;d>=0;d--)s=dec(s,a.keys[d]);
    for(int r=0;r<N;r++)a.matches+=g.p[j][r]==s[r];
    a.pt+=g.p[j];a.ct+=g.c[j];a.decrypted+=s;
   }
   if(a.matches>best.matches)best=a;
  }
 }
 return best;
}
int main(int argc,char**argv){
 fpower=atof(argv[1]);double coupling=atof(argv[2]);int anchor=atoi(argv[3]);
 int lo=atoi(argv[4]),hi=atoi(argv[5]);int best=0;
 vector<array<int,4>> jobs;vector<Problem> cases;Problem g;
 while(cin>>g.p[0]>>g.c[0]>>g.p[1]>>g.c[1])cases.push_back(g);
 for(int i=0;i<cases.size();i++)for(int x=lo;x<=hi;x++)for(int y=lo;y<=hi;y++)for(int z=lo;z<=hi;z++)jobs.push_back({i,x,y,z});
 cerr<<jobs.size()<<" jobs"<<endl;
 #pragma omp parallel for schedule(dynamic,4)
 for(int k=0;k<jobs.size();k++){
  auto [i,x,y,z]=jobs[k];auto r=solve(cases[i],x,y,z,anchor,coupling,.001,.73,25,4);
  #pragma omp critical
  {if(r.matches>best||r.matches>140){cout<<k<<" "<<i<<" ";r.print();best=max(best,r.matches);}}
 }
}
