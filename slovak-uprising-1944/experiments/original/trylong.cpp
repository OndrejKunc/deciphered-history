#include <bits/stdc++.h>
using namespace std;
float quad[26*26*26*26], tr[26*26*26], di[26*26], uni[26];
void train(){
 string line;
 ifstream f("slovak");
 while(f>>line)for(int i=3;i<line.size();i++){
 int a=line[i-3]-97,b=line[i-2]-97,c=line[i-1]-97,d=line[i]-97;
 quad[((a*26+b)*26+c)*26+d]++;tr[(b*26+c)*26+d]++;di[c*26+d]++;uni[d]++;
 }
 double total=accumulate(uni,uni+26,0.);
 for(int i=0;i<26*26*26*26;i++){
  double p=(uni[i%26]+5)/total;
  double q=(di[i%676]+30*p)/(uni[i/26%26]+30);
  double r=(tr[i%17576]+20*q)/(di[i/26%676]+20);
  double t=(quad[i]+10*r)/(tr[i/26]+10);
  quad[i]=log(t/p);
 }
}
float score(const char *s,int n){
 float sc=0; for(int i=3;i<n;i++)sc+=quad[((s[i-3]*26+s[i-2])*26+s[i-1])*26+s[i]];return sc;
}
struct Key {
 int n;int k[25];
 void dec(const char *s,char *d,int len,int off)const{
  int ii=0;
  for(int p=0;p<n;p++){
   int u=k[p]-k[off];u=u<0?u+n:u;
   for(int j=u;j<len;j+=n)d[j]=s[ii++];
  }
 }
};
int main(int argc,char**argv){
 train(); string src;cin>>src;
 Key keys[3];for(auto& t:keys){cin>>t.n;for(int i=0;i<t.n;i++)cin>>t.k[i];}
 int maxn=src.size(),mode=atoi(argv[1]);
 vector<array<int,4>> jobs;
 for(int ind=mode==0?0:9;ind<=(mode==0?maxn/5:9);ind++){
 int n=maxn-(ind>0)*5;
 if(mode==0) jobs.push_back({ind,0,n,0});
 else if(mode==1){
 for(int i=95;i<=n-95;i+=5){jobs.push_back({ind,0,i,0});jobs.push_back({ind,i,n,0});}
 }else for(int i=0;i<5;i++)for(int j=0;j<5;j++)jobs.push_back({ind,i,n-j,0});
 }
 float best=-1e9;
 #pragma omp parallel for schedule(dynamic)
 for(auto j:jobs){
 int ind=j[0];string s=src;if(ind>0)s.erase((ind-1)*5,5);
 int len=j[2]-j[1];s=s.substr(j[1],len);for(char& x:s)x-=97;
 int p[]={0,1,2};
 float hi=-1e9;string ans,txt;
 do{
 auto&a=keys[p[0]],&b=keys[p[1]],&c=keys[p[2]];
 char x[512],y[512],z[512];
 for(int k=0;k<c.n;k++){
 c.dec(s.c_str(),x,len,k);
 for(int m=0;m<b.n;m++){
 b.dec(x,y,len,m);
 for(int u=0;u<a.n;u++){
 a.dec(y,z,len,u);
 float sc=score(z,len)/sqrtf(len-3);
 if(sc>hi){
 hi=sc;ostringstream o;o<<sc<<" grp="<<ind<<" st="<<j[1]<<" l="<<len<<" "<<p[0]<<p[1]<<p[2]<<" "<<u+1<<" "<<m+1<<" "<<k+1;
 txt=string(z,len);for(char& h:txt)h+=97;ans=o.str();
 }
 }
 }
 }
 }while(next_permutation(p,p+3));
 #pragma omp critical
 {if(hi>best){best=hi;cout<<ans<<"\n"<<txt<<endl;}}
 }
}
