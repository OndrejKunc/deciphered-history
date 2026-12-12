#include "robust.cpp"
#undef main
#include <omp.h>
struct RNG{
 unsigned x;
 inline unsigned rn(){x ^= x << 13;x ^= x >> 17;x ^= x << 5;return x;}
 inline int gen(unsigned n){return ((long long)rn()*n)>>32;}
};
struct Result{double f=-1e9;string t,desc;void output(){cout<<f<<" "<<desc<<"\n"<<t<<endl;}};
int main(int argc,char**argv){
 init(); string src; cin>>src;
 Key keys[6]; for(auto& k:keys){cin>>k.n;for(int i=0;i<k.n;i++)cin>>k.k[i];}
 int maxw=atoi(argv[1]);int mode=atoi(argv[2]);int moves=atoi(argv[3]);int unknown=atoi(argv[4]);int incl=atoi(argv[5]);int N=atoi(argv[6]);
 string s=src;s.erase(40,5);int n=s.size();for(char& x:s)x-=97;
 vector<array<int,5>> jobs;
 for(int k=0;k<maxw;k++)for(int l=0;l<maxw;l++)if(incl||l!=k)
 for(int i=0;i<keys[k].n;i++)for(int j=0;j<keys[l].n;j++)if(mode!=1||i==j)
 for(int w=16;w<=22;w++)if(mode!=2||k!=2||l!=1||w==keys[0].n){
   if(mode==2&&(k!=2||l!=1))continue;
   for(int a=0;a<N;a++)jobs.push_back({k,l,i,j,w});
 }
 Result best;
 cerr<<jobs.size()<<" jobs "<<endl;
 double bias[26*26], trscore[26*26*26];
 for(int i=0;i<676;i++){bias[i]=r2[i/26][i%26];for(int c=0;c<26;c++)trscore[i*26+c]=r3[i/26][i%26][c];}
 #pragma omp parallel for schedule(dynamic,8)
 for(int ii=0;ii<jobs.size();ii++){
   auto [k,l,i,j,w]=jobs[ii];
   RNG rng{(unsigned)(ii+1)*137+123456};
   char x[520],y[520],z[520],a[520],b[520];const char *inp=s.data();int mp[520],idx[520],tmp[520];iota(idx,idx+n,0);
   if(unknown==0){
    keys[k].dec(inp,x,n,i);keys[l].dec(x,y,n,j);inp=y;
   }else if(unknown==1){keys[k].dec(inp,x,n,i);inp=x;gen(keys[l],idx,mp,n,j);}
   else {gen(keys[k],idx,tmp,n,i);gen(keys[l],tmp,mp,n,j);}
   Key ky{};ky.n=w;iota(ky.k,ky.k+w,0);
   for(int h=1;h<w;h++)swap(ky.k[h],ky.k[rng.gen(h+1)]);
   auto work=[&](Key key){
    if(unknown==0)key.dec(inp,z,n,0); // adapt below
    else{key.dec(inp,a,n,0);for(int h=0;h<n;h++)z[h]=a[mp[h]];}
   };
   double cur=-1e9;Result res;
   for(int step=0;step<=moves;step++){
    int e=rng.gen(w),f=rng.gen(w-1);if(f>=e)f++;
    Key q=ky;
    if(rng.gen(4)==0) {
     if(e<f)rotate(q.k+e,q.k+e+1,q.k+f+1);else rotate(q.k+f,q.k+e,q.k+e+1);
    }
    else if(rng.gen(4)==0){int u=1+rng.gen(min({w-e,w-f,abs(e-f)}));swap_ranges(q.k+e,q.k+e+u,q.k+f);}
    else swap(q.k[e],q.k[f]);
    int m=0;
    for(int h=0;h<w;h++)for(int pos=q.k[h];pos<n;pos+=w)a[pos]=inp[m++];
    if(unknown==0)memcpy(z,a,n);else for(int h=0;h<n;h++)z[h]=a[mp[h]];
    double fit=0;for(int h=1;h<n;h++)fit+=bias[z[h-1]*26+z[h]];
    double t=(1.-1.*step/moves)*3.2+.22;
    if(fit>=cur||fit-cur>t*log((rng.rn()+.1)*2.3283064365386963e-10)){
     ky=q;cur=fit;
     if(fit>res.f){
      res.f=fit;res.t=string(z,n);
      res.desc=to_string(k)+" "+to_string(l)+" start="+to_string(i+1)+" "+to_string(j+1)+" w="+to_string(w)+" ";
      for(int h=0;h<w;h++)res.desc+=to_string(q.k[h])+",";
     }
    }
   }
   #pragma omp critical
   {if(res.f>best.f){best=res;for(auto& x:best.t)x+=97;best.output();}}
 }
 return 0;
}
