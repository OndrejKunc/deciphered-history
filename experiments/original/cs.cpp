#define main firstmain
#include "solve265.cpp"
#undef main
int main(int argc,char**argv){
 vector<pair<string,string>> inputs;string p,c;
 while(cin>>p>>c)inputs.push_back({p,c});
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<inputs.size();i++){
  auto& [pt,ct]=inputs[i];
  for(float power:{.9f,1.f,1.1f,1.25f})for(float eps:{.001f,.003f,.006f})for(float alpha:{.4f,.65f,.85f}) {
   int b=N==265;auto r=solve(pt,ct,18-b,19,20,5-b,0,power,eps,alpha,30,6);
   if(r.matches>i+90-10){
    #pragma omp critical
    {cout<<i+90<<" "<<power<<" "<<eps<<" "<<alpha<<" "<<r.matches<<" "<<r.decrypted<<endl;}
   }
  }
 }
}
