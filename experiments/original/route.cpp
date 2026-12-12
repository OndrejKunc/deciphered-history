#define main variantmain
#include "var.cpp"
#undef main
vector<Variation> routes(Key key,int n,int mode,int fix,int extra=0){
 vector<Variation> v; int w=key.n;
 for(int f=0;f<w;f++){
  if(fix&&f!=fix-1)continue;
  auto emit=[&](vector<int>&p,string tag){
   Variation z; z.p.resize(n);z.name=tag+"@"+to_string(f+1);for(int j=0;j<n;j++)z.p[p[j]]=j;v.push_back(z);
  };
  if(mode==0){
   for(int a:{0,1,2,3,4,5})for(int g:{0,1}){
    vector<int> p;
    for(int u=0;u<w;u++){
     int i=g?w-u-1:u;
     int l=(key.k[i]-key.k[f]+w)%w;int b=p.size();
     for(int j=l;j<n;j+=w)p.push_back(j);
     if(a==1||(a==2&&i%2)||(a==3&&!(i%2))||(a==4&&l%2)||(a==5&&!(l%2)))reverse(p.begin()+b,p.end());
    }
    emit(p,"r"+to_string(a)+"d"+to_string(g));
    if(a<=1){
      vector<int> y(n);for(int j=0;j<n;j++)y[p[j]]=j;
      emit(y,"inv"+to_string(a)+"d"+to_string(g));
    }
   }
  }else if(mode==1){
   for(int a=0;a<15;a++){
    vector<int> p;
    for(int i=0;i<w;i++){
     int l=(key.k[i]-key.k[f]+w)%w;
     if(a==0||a>2){
      for(int j=l,m=0;j<n;j+=w,m++){
       if(a>2){
        int shift=(a-3)/2+1;
        int rw=min(w,n-m*w);
        int k=((a&1)?1:-1)*shift;
        p.push_back(m*w+(l+rw*200+k*m)%rw);
       }else p.push_back(j);
      }
     }else{
      for(int j=l,m=0;j<n;j+=w,m++)p.push_back(w*m+(((m&1)==a-1)?min(w,n-w*m)-1-l:l));
     }
    }
    emit(p,"s"+to_string(a));
   }
  }else if(mode==2){
   vector<int> p;
   for(int u=0;u<w;u++){int l=(key.k[u]-key.k[f]+w)%w;for(int j=l;j<n;j+=w)p.push_back(j);}
   emit(p,"O");
   for(int ht=6;ht<=n/w-4;ht++){
    for(int type=0;type<3;type++){
     p.clear();
     vector<int> pp;
     for(int u=0;u<w;u++){
      int l=(key.k[u]-key.k[f]+w)%w;
      for(int j=l;j<n;j+=w)((j<ht*w)?p:pp).push_back(j);
     }
     if(type==1)swap(p,pp);if(type==2)reverse(pp.begin(),pp.end());
     p.insert(p.end(),pp.begin(),pp.end());
     emit(p,"B"+to_string(ht)+"."+to_string(type));
    }
   }
  }else if(mode==3){
   for(int d=0;d<=w;d++){
    vector<int> p;
    for(int t=0;t<w;t++){
     int k=(key.k[t]-key.k[f]+w)%w;
     int a=k-d;if(a<0)a+=w;
     for(int j=a;j<n;j+=w)p.push_back(j);
    }
    if(d==0||d==w)emit(p,"same");
    for(int j:{1,-1}){
      auto q=p;
      rotate(q.begin(),q.begin()+(j*d+n)%n,q.end());
      emit(q,"rot"+to_string(j*d));
    }
   }
  }
 }
 return v;
}
int main(int argc,char**argv){
 init();string orig;cin>>orig;
 Key keys[3];for(auto& t:keys){cin>>t.n;for(int i=0;i<t.n;i++)cin>>t.k[i];}
 int mode=atoi(argv[1]);int fix=atoi(argv[2]);int order=atoi(argv[3]);
 string s=orig;s.erase(40,5);int n=s.size();for(char& x:s)x-=97;
 int p[]={0,1,2};
 double best=-999;
 do{
  for(int g=fix>=0?fix:1;g<=(fix>=0?fix:17);g++){
   auto v0=routes(keys[p[0]],n,mode,g),v1=routes(keys[p[1]],n,mode,g),v2=routes(keys[p[2]],n,mode,g);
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
