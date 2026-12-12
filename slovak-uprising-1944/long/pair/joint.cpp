// Coupled search for two related ragged triple transpositions.
// Alternate local key changes and sequence alignment. The alignment allows
// substitutions and variable-length editorial differences in either copy.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
constexpr int capacity=512, maxw=22;
using Text=array<uint8_t,capacity>;
using Positions=array<int,capacity>;
struct Random {
    uint32_t v;
    uint32_t next(){v^=v<<13;v^=v>>17;v^=v<<5;return v;}
    int pick(int n){return uint64_t(next())*n>>32;}
};
struct Key {
    int w;
    array<int,maxw> cols{};
    void rotate_to(int r) {
        int f=cols[r];
        for(int i=0;i<w;i++) cols[i]=(cols[i]-f+w)%w;
    }
    void randomize(Random& g,int width,int anchor) {
        w=width;
        iota(cols.begin(),cols.begin()+w,0);
        for(int i=1;i<w;i++) swap(cols[i],cols[g.pick(i+1)]);
        rotate_to(anchor);
    }
    void change(Random& g,int r,int n) {
        int x=g.pick(w),y=g.pick(w-1);
        if(y>=x) ++y;
        if(x>y) swap(x,y);
        int type=g.pick(100);
        if(type<35) {
            // Swapping two same-height columns preserves every slice boundary.
            for(int t=0;t<10;++t) {
                if(x!=r && y!=r && ((cols[x]<n%w)==(cols[y]<n%w))) break;
                x=g.pick(w); y=g.pick(w-1); if(y>=x) ++y;
            }
            swap(cols[x],cols[y]);
        } else if(type<60) swap(cols[x],cols[y]);
        else if(type<76) rotate(cols.begin()+x,cols.begin()+x+1+g.pick(y-x),cols.begin()+y+1);
        else if(type<86) {
            int m=1+g.pick(min(y-x,w-y));
            swap_ranges(cols.begin()+x,cols.begin()+x+m,cols.begin()+y);
        } else if(type<93) reverse(cols.begin()+x,cols.begin()+y+1);
        else {
            int step=g.pick(y-x)+1;
            for(int i=0;i<w;i++) if(cols[i]>=x && cols[i]<=y)
                cols[i]=x+(cols[i]-x+step)%(y-x+1);
        }
        if(cols[r]!=0) swap(cols[r],*find(cols.begin(),cols.begin()+w,0));
    }
    void undo(const Text& src,Text& dst,int n) const {
        int pos=0;
        for(int j=0;j<w;j++) for(int i=cols[j];i<n;i+=w) dst[i]=src[pos++];
    }
};
using Keys=array<Key,3>;
struct Side {
    int n,anchor;
    Keys keys;
    Text layer[4]{};
    void decode() {
        for(int i=2;i>=0;--i) keys[i].undo(layer[i+1],layer[i],n);
    }
    string plain()const{
        string s;
        for(int i=0;i<n;++i)s+=char(layer[0][i]+'a');
        return s;
    }
};
float tri[26][26][26],match_weight[26];
void train(const string& raw) {
    float di[26][26]{},uni[26]{};
    for(int i=0;i<int(raw.size());++i) {
        int c=raw[i]-'a';
        ++uni[c];
        if(i)++di[raw[i-1]-'a'][c];
        if(i>1)++tri[raw[i-2]-'a'][raw[i-1]-'a'][c];
    }
    for(int c=0;c<26;c++) {
        float prior=(uni[c]+3)/(raw.size()+78);
        match_weight[c]=min(4.5f,-log(prior));
        for(int a=0;a<26;a++)for(int b=0;b<26;b++) {
            float pair=(di[b][c]+20*prior)/(uni[b]+20);
            float cond=(tri[a][b][c]+12*pair)/(di[a][b]+12);
            tri[a][b][c]=log(.3f+.7f*cond/prior);
        }
    }
}
float language(const Text& s,int n) {
    float sum=0;
    for(int i=2;i<n;i++) sum+=tri[s[i-2]][s[i-1]][s[i]];
    return sum;
}
struct Alignment {
    Text expected[2];
    int paired,hits,run;
    float value;
    void reset() {
        for(auto& q:expected) q.fill(255);
        value=0;paired=0;hits=0;run=0;
    }
    void pair(const Side *p,int i,int j,int& streak) {
        auto a=p[0].layer[0][i],b=p[1].layer[0][j];
        expected[0][i]=b;expected[1][j]=a;
        ++paired;
        if(a==b) {
            ++hits;value+=match_weight[a];run=max(run,++streak);
        } else streak=0;
    }
    void straight(const Side *p,int shift) {
        reset();
        int streak=0;
        for(int i=max(0,-shift);i<min(p[0].n,p[1].n-shift);i++) pair(p,i,i+shift,streak);
    }
    // Global alignment in a diagonal band with affine indel costs. Each
    // opening costs more than two common-letter matches. Traces are per thread.
    void update(const Side *p) {
        constexpr int band=48, stride=2*band+3;
        constexpr float low=-1e7f,open=7,extend=.38f;
        uint8_t trace[capacity+1][stride];
        float prev[stride],curr[stride],gap[stride];
        int n=p[0].n,m=p[1].n;
        fill(prev,prev+stride,low);fill(gap,gap+stride,low);
        for(int i=0;i<=n;++i) {
            float horiz=low;
            fill(curr,curr+stride,low);
            for(int j=max(i-band,0);j<=min(m,i+band);++j) {
                int d=j-i+band+1;
                if(i==0 && j==0){curr[d]=0;trace[i][d]=0;continue;}
                int info=0;
                if(gap[d+1]-extend>prev[d+1]-open) info|=4;
                gap[d]=max(gap[d+1]-extend,prev[d+1]-open);
                if(horiz-extend>curr[d-1]-open)info|=8;
                horiz=max(horiz-extend,curr[d-1]-open);
                float best=low;int tag=0;
                if(i && j) {
                    int x=p[0].layer[0][i-1],y=p[1].layer[0][j-1];
                    best=prev[d]+(x==y?match_weight[x]:-.33f);
                }
                if(gap[d]>best){best=gap[d];tag=1;}
                if(horiz>best){best=horiz;tag=2;}
                curr[d]=best;trace[i][d]=info|tag;
            }
            copy(curr,curr+stride,prev);
        }
        reset();
        int streak=0,state=0;
        for(int i=n,j=m;i||j;) {
            int d=j-i+band+1;
            int bits=trace[i][d];
            int dir=state?state:(bits&3);
            if(!dir){pair(p,--i,--j,streak);continue;}
            if(dir==1){--i;state=(bits&4)?1:0;}
            if(dir==2){--j;state=(bits&8)?2:0;}
            streak=0;
        }
    }
    float similarity(const Text& s,int side,int n) const {
        float sum=0;
        for(int i=0;i<n;i++) sum+=s[i]==expected[side][i]?match_weight[s[i]]:0;
        return sum;
    }
};
struct Best {
    float value=-1e30;
    int restart=-1;
    Side p[2];
    void save(const Side *s,float score,int id){
        if(score>value) {value=score;restart=id;p[0]=s[0];p[1]=s[1];}
    }
    void output()const{
        Alignment a;
        a.update(p);
        cout<<restart<<" score "<<value<<" matched "<<a.hits<<"/"<<a.paired<<" run "<<a.run<<"\n";
        for(const auto& side:p) {
            for(const auto& k:side.keys) {
                cout<<"order";
                for(int i=0;i<k.w;i++) cout<<" "<<k.cols[i]+1;
                cout<<"\n";
            }
            cout<<side.plain()<<"\n";
        }
        cout<<flush;
    }
};
vector<Keys> bank;
float expnoise[65536];
Best search(const Side* input,int id,int steps,int mode,int perturb,uint32_t seed) {
    Random g{seed+uint32_t(id)*982451653U+71U};
    g.next();g.next();
    Side p[2]={input[0],input[1]};
    for(int j=0;j<2;j++) {
        auto& s=p[j];
        int h=j;
        if(mode==1)h=g.pick(bank.size());
        s.keys=bank[h];int w=22;
        for(int i=0;i<3;i++) {
            if(mode==2 || mode==5) s.keys[i].w=16+g.pick(7);
            if(mode==5 && j==0 && (id/3)%3==2) s.keys[i].w=21+g.pick(2);
            w=min(w,s.keys[i].w);
        }
        s.anchor=g.pick(w);
        // Conditional Bern indicator readings 8, 11 and 21 (one-based).
        if(mode==5 && j==0) s.anchor=array<int,3>{7,10,20}[(id/3)%3];
        if(mode==0 || mode==4) {
            auto& k=s.keys[0];
            s.anchor=find(k.cols.begin(),k.cols.begin()+k.w,0)-k.cols.begin();
        }
        for(auto& k:s.keys) {
            if(mode>=2 && mode!=4) k.randomize(g,k.w,s.anchor);
            else {
                k.rotate_to(s.anchor);
                for(int z=0;z<perturb;z++) k.change(g,s.anchor,s.n);
            }
        }
        if(mode==4) for(int i=0;i<3;i++) if(i==id%3)
            s.keys[i].randomize(g,s.keys[i].w,s.anchor);
        s.decode();
    }
    Alignment a;
    int diff=p[1].n-p[0].n;
    a.straight(p,id%3==0?0:id%3==1?diff:g.pick(diff+1));
    float lang[]={language(p[0].layer[0],p[0].n),language(p[1].layer[0],p[1].n)};
    float weight=(id%4==0?.45f:id%4==1?1.1f:id%4==2?1.8f:.8f);
    Best best;
    Text tmp[3];
    for(int t=0;t<steps;t++) {
        if(t%768==0 && (t>steps/5||mode==0||mode==4)) {
            a.update(p);
            best.save(p,lang[0]+lang[1]+a.value,id);
        }
        int j=g.pick(2),r=(mode==4 && t<steps*2/3)?id%3:g.pick(3);
        Side& s=p[j];
        Key trial=s.keys[r];
        trial.change(g,s.anchor,s.n);
        trial.undo(s.layer[r+1],tmp[r],s.n);
        for(int i=r-1;i>=0;--i) s.keys[i].undo(tmp[i+1],tmp[i],s.n);
        float l=language(tmp[0],s.n),v=a.similarity(tmp[0],j,s.n);
        float change=l-lang[j]+weight*(v-a.value);
        float temp=.3f+((id%5)*.8f+2.7f)*(steps-t)/steps;
        if(change>=0||-change<temp*expnoise[g.next()>>16]) {
            s.keys[r]=trial;
            for(int i=0;i<=r;i++)copy_n(tmp[i].begin(),s.n,s.layer[i].begin());
            lang[j]=l;
            // Keep the displacement map but refresh both sets of letters.
            // Overwrite the expected letters of the other endpoint in pair order.
            int k=0;
            for(int i=0;i<s.n;i++) if(a.expected[j][i]!=255) {
                while(a.expected[1-j][k]==255) ++k;
                a.expected[1-j][k++]=tmp[0][i];
            }
            a.value=v;
            best.save(p,lang[0]+lang[1]+v,id);
        }
    }
    Alignment final_map;
    final_map.update(best.p);
    best.value=language(best.p[0].layer[0],best.p[0].n)
              +language(best.p[1].layer[0],best.p[1].n)+final_map.value;
    return best;
}
int main(int argc,char**argv){
    if(argc!=6)throw runtime_error("joint starts steps mode perturb seed");
    int repeats=stoi(argv[1]),steps=stoi(argv[2]),mode=stoi(argv[3]),perturb=stoi(argv[4]);
    uint32_t seed=stoul(argv[5]);
    if(repeats<1||steps<1||mode<0||mode>5||perturb<0) throw runtime_error("invalid arguments");
    auto read=[](){
        string s;
        if(!(cin>>s)||s.find_first_not_of("abcdefghijklmnopqrstuvwxyz")!=string::npos) throw runtime_error("bad text");
        return s;
    };
    train(read());
    for(int i=0;i<65536;i++) expnoise[i]=-log((i+.5)/65536.);
    int n;if(!(cin>>n)||n<2||n>40)throw runtime_error("missing seeds");
    for(int h=0;h<n;h++) {
        Keys triple;
        for(auto& k:triple) {
            if(!(cin>>k.w)||k.w<16||k.w>maxw)throw runtime_error("bad width");
            for(int j=0;j<k.w;j++) if(!(cin>>k.cols[j]))throw runtime_error("short key");
            auto test=k.cols;
            sort(test.begin(),test.begin()+k.w);
            for(int j=0;j<k.w;j++)if(test[j]!=j)throw runtime_error("bad order");
        }
        bank.push_back(triple);
    }
    Side input[2];
    for(auto& q:input){
        string s=read();
        if(s.size()>capacity || s.size()<40) throw runtime_error("bad length");
        q.n=int(s.size());
        for(int i=0;i<q.n;i++) q.layer[3][i]=s[i]-'a';
    }
    if(input[0].n>input[1].n||input[1].n-input[0].n>48) throw runtime_error("out of band");
    Best best;
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<repeats;i++){
        auto cur=search(input,i,steps,mode,perturb,seed);
        #pragma omp critical
        if(cur.value>best.value || (cur.value==best.value&&i<best.restart)) best=cur;
    }
    best.output();
}
