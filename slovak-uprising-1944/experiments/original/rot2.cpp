#define main firstmain
#include "trylong.cpp"
#undef main
void convert(Key&key,int start,int d,int inverse,int dir,int both){
 if(inverse){
   Key old=key;
   for(int i=0;i<key.n;i++)key.k[old.k[i]]=i;
 }
 int g=key.n;
 if(both==0)rotate(key.k,key.k+d%g,key.k+g);
 if(both==1)rotate(key.k,key.k+start%g,key.k+g);
 if(both==2)rotate(key.k,key.k+(g-d)%g,key.k+g);
 if(dir&1) reverse(key.k,key.k+g);
 if(dir&2) for(int j=0;j<key.n;j++)key.k[j]=g-key.k[j]-1;
}
int main(int argc,char**argv){
 train(); string src;cin>>src;
 Key keys[3];for(auto& t:keys){cin>>t.n;for(int i=0;i<t.n;i++)cin>>t.k[i];}
 int maxn=src.size();
 string s=src;s.erase(40,5);int len=s.size();for(char& x:s)x-=97;
 float best=-1e9;
 #pragma omp parallel for schedule(dynamic)
 for(int q=0;q<22*2*4;q++){
 int start=q%22,inv=q/22%2,dir=q/44;
 int p[]={0,1,2};
 float hi=-1e9;string ans,txt;
 do{
 Key a=keys[p[0]],b=keys[p[1]],c=keys[p[2]];
 for(auto key:{&a,&b,&c})convert(*key,start,start,inv,dir,0);
 char x[512],y[512],z[512];
 for(int k=0;k<c.n;k++){
 c.dec(s.c_str(),x,len,k);
 for(int m=0;m<b.n;m++){
 b.dec(x,y,len,m);
 for(int u=0;u<a.n;u++){
 a.dec(y,z,len,u);
 float sc=score(z,len)/sqrtf(len-3);
 if(sc>hi){
 hi=sc;ostringstream o;o<<sc<<" inv="<<inv<<" dir="<<dir<<" start="<<start<<" "<<p[0]<<p[1]<<p[2]<<" "<<u+1<<" "<<m+1<<" "<<k+1;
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
