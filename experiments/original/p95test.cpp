#define main first
#include "solve95.cpp"
#undef main
int main(int argc,char**argv){
 vector<pair<string,string>> cases;string p,c;vector<array<int,3>> v;
 int x,y,z;
 while(cin>>p>>c>>x>>y>>z){cases.push_back({p,c});v.push_back({x,y,z});}
 vector<tuple<float,float,float>> jobs;
 for(float power:{.8f,.9f,1.f,1.1f,1.25f})for(float eps:{.0001f,.0005f,.002f,.006f})for(float alpha:{.4f,.7f,.85f})jobs.emplace_back(power,eps,alpha);
 #pragma omp parallel for schedule(dynamic)
 for(int k=0;k<jobs.size();k++){
  auto [pw,e,a]=jobs[k];int ok=0,best=0;
  for(int i=0;i<cases.size();i++){auto [x,y,z]=v[i];auto r=solve(cases[i].first,cases[i].second,x,y,z,2,0,pw,e,a,38,7);ok+=r.matches>=90;best=max(best,r.matches);}
  #pragma omp critical
  {cout<<ok<<" "<<best<<" "<<pw<<" "<<e<<" "<<a<<endl;}
 }
}
