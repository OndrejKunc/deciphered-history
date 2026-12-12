#include "robust.cpp"
struct Variation{vector<short> p;string name;};
vector<Variation> variants(Key key,int n,int mode,int fix=0,int extra=0){
 vector<Variation> v; int w=key.n;
 auto insert=[&](vector<int> k,string tag,int pos=-1){
  int w=k.size();
  for(int off=0;off<w;off++){
   if(fix&&off+1!=fix)continue;
   if(pos>=0&&off!=pos)continue;
   Variation z; z.p.resize(n);z.name=tag+"@"+to_string(off+1);
   int a=0;
   for(int j:k)for(int col=(j-k[off]+w)%w;col<n;col+=w)z.p[col]=a++;
   v.push_back(move(z));
  }
 };
 vector<int> k(key.k,key.k+w);
 if(mode==0||mode==1){
  for(int i=0;i<w;i++){
   insert(k,to_string(i));rotate(k.begin(),k.begin()+1,k.end());
  }
 }else if(mode==2){
  for(int i=0;i<w;i++){
   for(int j=0;j<w;j++)if(i<j){
    swap(k[i],k[j]);insert(k,to_string(i)+"-"+to_string(j));swap(k[i],k[j]);
   }
  }
  insert(k,"s");
 }else if(mode==3){
  for(int i=0;i<w;i++){
   auto l=k; l.erase(l.begin()+i);
   for(auto &a:l)if(a>k[i])a--;
   insert(l,"del"+to_string(i));
  }
  insert(k,"s");
 }else if(mode==4){
  for(int i=0;i<=w;i++)for(int j=0;j<=w;j++){
   auto l=k; for(auto &a:l)if(a>=j)a++;
   l.insert(l.begin()+i,j);
   insert(l,to_string(i)+"+"+to_string(j));
  }
 }else if(mode==5){
  for(int i=0;i<w;i++)for(int j=0;j<w;j++)if(i!=j){
   auto l=k; l.erase(l.begin()+i);l.insert(l.begin()+j,k[i]);
   insert(l,to_string(i)+">"+to_string(j));
  }
  insert(k,"s");
 }else if(mode==6){
   vector<int> l=k;
   for(int s=0;s<4;s++){
    l=k;if(s&1)reverse(l.begin(),l.end());if(s&2)for(auto&j:l)j=w-1-j;
    for(int inv=0;inv<2;inv++){
      if(inv){auto q=l;for(int j=0;j<w;j++)l[q[j]]=j;}
      insert(l,to_string(s)+"r"+to_string(inv));
    }
   }
 }else if(mode==7){
  for(int i=0;i<w;i++)for(int j=0;j<w;j++)if(gcd(i,w)==1){
   auto l=k;for(int t=0;t<w;t++)l[t]=k[(t*i+j)%w];insert(l,to_string(i)+"*"+to_string(j));
  }
 }else if(mode==8){
  for(int i=0;i<w;i++)for(int j=0;j<w;j++)if(gcd(i,w)==1){
   auto l=k;for(int t=0;t<w;t++)l[t]=k[t]*i%w;rotate(l.begin(),l.begin()+j,l.end());insert(l,to_string(i)+"p"+to_string(j));
  }
 }
 return v;
}
inline double val(char *y,const short *u,int n){
 double sum=0;for(int h=1;h<n;h++)sum+=r2[(int)y[u[h-1]]][(int)y[u[h]]];
 return sum;
}
int variantmain(int argc,char**argv){
 init();string orig;cin>>orig;
 Key keys[3];for(auto& t:keys){cin>>t.n;for(int i=0;i<t.n;i++)cin>>t.k[i];}
 int mode=atoi(argv[1]);int fix=atoi(argv[2]);int order=atoi(argv[3]);
 string s=orig;s.erase(40,5);int n=s.size();for(char& x:s)x-=97;
 int p[]={0,1,2};
 double best=-999;
 do{
  for(int g=fix>=0?fix:1;g<=(fix>=0?fix:17);g++){
   auto v0=variants(keys[p[0]],n,mode,g),v1=variants(keys[p[1]],n,mode,g),v2=variants(keys[p[2]],n,mode,g);
   #pragma omp parallel for schedule(dynamic)
   for(int k=0;k<v2.size();k++){
    char x[512],y[512];
    double f=-999;string ans,txt;
    for(int j=0;j<n;j++)x[j]=s[v2[k].p[j]];
    for(auto &m:v1){
     for(int j=0;j<n;j++)y[j]=x[m.p[j]];
     for(auto &u:v0){
      auto sc=val(y,u.p.data(),n);
      if(sc>f){f=sc;txt.resize(n);for(int j=0;j<n;j++)txt[j]=y[u.p[j]]+97;
       ans=to_string(p[0])+to_string(p[1])+to_string(p[2])+" "+u.name+" "+m.name+" "+v2[k].name;
      }
     }
    }
    #pragma omp critical
    {if(f>best){best=f;cout<<best<<" "<<ans<<"\n"<<txt<<endl;}}
   }
  }
 }while(order&&next_permutation(p,p+3));
}
