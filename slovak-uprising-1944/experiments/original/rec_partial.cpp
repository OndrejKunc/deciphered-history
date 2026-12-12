#define main oldmain
#include "mzv-1944/recover.cpp"
#undef main
int main(int argc,char**argv){
  string c;cin >> c;
  int i,j,k,a;cin>>i>>j>>k>>a;
  string t;while(cin>>t){
   auto r=search(t,c,Job{i,j,k,a-1,0});cout<<t.size()<<" "<<r.matches<<" "<<r.text<<"\n";
  }
}
