#include "robust.cpp"
#include <omp.h>
struct RNG{
 unsigned x;
 inline unsigned rn(){x ^= x << 13;x ^= x >> 17;x ^= x << 5;return x;}
 inline int gen(unsigned n){return ((long long)rn()*n)>>32;}
};
struct Perm {
 int w;unsigned char a[28];
 void shuffle(RNG&r,int n,int fixed){w=n;iota(a,a+n,0);for(int i=1;i<w;i++)swap(a[i],a[r.gen(i+1)]);if(fixed>=0)swap(*find(a,a+w,0),a[fixed]);}
 void shift(int pos){int f=a[pos];for(int i=0;i<w;i++){int b=a[i]-f;a[i]=b+(b<0?w:0);}}
 void swap2(int i,int j,int n){for(int h=0;h<n;h++)swap(a[i+h],a[j+h]);}
 void mut(RNG&r,int fixed,int n){
  int i,j,h;
  int type=r.gen(100);
  if(type<35&&n%w){
   int b=n%w;
   i=r.gen(w);if(i==fixed||((a[i]<b?b:w-b)<(a[i]<b&&fixed>=0?3:2)))type=39;
   else{do{j=r.gen(w);}while(i==j||j==fixed||((a[i]<b)!=(a[j]<b)));swap(a[i],a[j]);return;}
  }
  do{i=r.gen(w);j=r.gen(w);}while(i==j||i==fixed||j==fixed);
  if(type<63)swap(a[i],a[j]);
  else if(type<77){h=1+r.gen(min({w-i,w-j,abs(i-j),6}));swap2(i,j,h);}
  else if(type<91){if(i>j)swap(i,j);rotate(a+i,a+i+1+r.gen(j-i),a+j+1);}
  else if(type<96){if(i>j)swap(i,j);reverse(a+i,a+j+1);}
  else if(type<99)shift(i);
  else {int x=a[i],y=a[j];if(x>y)swap(x,y);int d=r.gen(y-x)+1;for(int k=0;k<w;k++)if(a[k]>=x&&a[k]<=y){int b=a[k]+d;a[k]=(b>y?b-y+x-1:b);}}
  if(fixed>=0 && a[fixed]!=0)swap(a[fixed],*find(a,a+w,0));
 }
 inline void dec(const unsigned char* __restrict s,unsigned char* __restrict d,int n)const{
  int t=0;for(int i=0;i<w;i++)for(int j=a[i];j<n;j+=w)d[j]=s[t++];
 }
 string rep()const{ostringstream o; for(int i=0;i<w;i++)o<<(int)a[i]<<",";return o.str();}
};
struct State{
 Perm k[3]; unsigned char s[3][512]{}; float fit;
 string str(int n)const{string r;for(int i=0;i<n;i++)r+=s[0][i]+97;return r;}
 string rep()const{ostringstream a; for(auto&p:k)a<<p.rep()<<" ";return a.str();}
};
float v2[26][26],v3[26][26][26];
int mode;
inline float scorelm(const unsigned char* x,int n){
 float a=0;
 if(mode==0){
 for(int i=1;i<n;i++)a+=v2[x[i-1]][x[i]];
 } else if(mode==1){
 for(int i=2;i<n;i++)a+=v3[x[i-2]][x[i-1]][x[i]];
 } else {
 for(int i=3;i<n;i++)a+=quad[((x[i-3]*26+x[i-2])*26+x[i-1])*26+x[i]];
 }
 return a;
}
int main(int argc,char**argv){
 init();for(int i=0;i<26;i++)for(int j=0;j<26;j++){v2[i][j]=r2[i][j];for(int k=0;k<26;k++)v3[i][j][k]=r3[i][j][k];}
 string ori;cin>>ori;Key keys[3];for(auto& t:keys){cin>>t.n;for(int i=0;i<t.n;i++)cin>>t.k[i];}
 int starts=atoi(argv[1]),steps=atoi(argv[2]),pins=atoi(argv[3]),near=atoi(argv[4]);mode=atoi(argv[5]);int vary=atoi(argv[6]);float tempstart=atof(argv[7]),tempend=atof(argv[8]);int seed=atoi(argv[9]);
 string s=ori;s.erase(40,5);int n=s.size();for(char& x:s)x-=97;
 vector<float> table(65536);for(int i=0;i<65536;i++)table[i]=-log((i+.5)/65536.);
 auto input=(unsigned char*)s.data();
 State best;best.fit=-1e9;
 #pragma omp parallel for schedule(dynamic)
 for(int r=0;r<starts;r++){
  RNG rng{(unsigned)(r+1)*137+(unsigned)seed*286357};rng.rn();rng.rn();
  int fixed=pins==-1?(r%16):(pins-1);
  State cur,t,hi;hi.fit=cur.fit=-1e9;
  for(int d=2;d>=0;d--){
    int w=keys[d].n;
    if(d>=vary)w=1;else if(vary==1&&!d)w=16+(r/16)%7;
    if(d<vary){int e=r;w=16+(d==0?e%7:d==1?e/7%7:e/49%7);}
    cur.k[d].shuffle(rng,w,fixed);
    if(near>=0&&w==keys[d].n){for(int j=0;j<w;j++)cur.k[d].a[j]=keys[d].k[j];
     cur.k[d].shift(fixed<0?rng.gen(w):fixed);for(int h=0;h<near;h++)cur.k[d].mut(rng,fixed,n);
    }
    cur.k[d].dec(d==2?input:cur.s[d+1],cur.s[d],n);
  }
  hi=cur;hi.fit=cur.fit=scorelm(cur.s[0],n);
  for(int i=0;i<steps;i++){
   int m=rng.gen(vary);
   t.k[m]=cur.k[m];t.k[m].mut(rng,fixed,n);
   t.k[m].dec(m==2?input:cur.s[m+1],t.s[m],n);
   for(int j=m-1;j>=0;j--)cur.k[j].dec(t.s[j+1],t.s[j],n);
   float fit=scorelm(t.s[0],n);
   float temp=tempend+(tempstart-tempend)*(steps-i)/steps;
   if(fit>=cur.fit||cur.fit-fit<temp*table[rng.gen(65536)]){
     cur.k[m]=t.k[m];for(int j=0;j<=m;j++)memcpy(cur.s[j],t.s[j],n);
     cur.fit=fit;if(fit>hi.fit)hi=cur;
   }
  }
  #pragma omp critical
  {if(hi.fit>best.fit){best=hi;cout<<r<<" "<<fixed+1<<" "<<hi.fit<<" "<<hi.rep()<<"\n"<<hi.str(n)<<endl;}}
 }
 return 0;
}
