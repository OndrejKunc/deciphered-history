#define main firstmain
#include "trylong.cpp"
#undef main
int main(int argc,char**argv){
 train(); string src; cin>>src;
 Key keys[9]; for(auto& k:keys){cin>>k.n;for(int i=0;i<k.n;i++)cin>>k.k[i];}
 int num=atoi(argv[1]);int mode=atoi(argv[2]);int w=atoi(argv[3]);
 string s=src;s.erase(40,5);int n=s.size();for(char& x:s)x-=97;
 vector<pair<int,int>> jobs;
 for(int k=0;k<pow(w,num);k++)for(int i=0;i<keys[k%w].n;i++) jobs.push_back({k,i});
 float best=-1e9;
 #pragma omp parallel for schedule(dynamic)
 for(int ix=0;ix<jobs.size();ix++){auto [k,start]=jobs[ix];
  char out[7][520];int perm[7];int p=k;
  for(int j=0;j<num;j++){perm[j]=p%w;p/=w;}
  float hi=-1e9;string t,desc;
  int off[7];memcpy(out[0],s.data(),n);
  auto loop=[&](auto &self,int j)->void{
   if(j==num){
    float sc=score(out[j],n);if(sc>hi){
     hi=sc;t=string(out[j],n);for(auto&c:t)c+=97;
     ostringstream q;for(int i=0;i<num;i++)q<<perm[i]<<":"<<off[i]+1<<" ";desc=q.str();
    }
    return;
   }
   auto&key=keys[perm[j]];
   for(int a=0;a<key.n;a++){
    if((!j||mode==1)&&a!=start)continue;
    if(j&&mode==2&&a!=start&&a!=off[j-1]&&a!=off[j-1]+1&&a!=off[j-1]-1)continue;
    off[j]=a;key.dec(out[j],out[j+1],n,a);
    self(self,j+1);
   }
  };
  loop(loop,0);
  #pragma omp critical
  {if(hi>best){best=hi;cout<<best<<" "<<desc<<"\n"<<t<<endl;}}
 }
}
