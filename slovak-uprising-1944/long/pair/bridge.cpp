// Simultaneous key recovery from enough corresponding letters, in a given
// geometry. Each side sends the other its extrinsic letter distributions.
#define MZV_LAYERS_ONLY
#include "../../recover.cpp"
struct Spec {
    string cipher, prefix;
    int a, b, c, origin;
    int size() const { return int(cipher.size()); }
    void read() {
        if(!(cin>>cipher>>prefix>>a>>b>>c>>origin))throw runtime_error("truncated case");
        if(prefix=="-")prefix.clear();
        if(size()>MAX_N||size()<50||prefix.size()>cipher.size()||
           min({a,b,c})<MIN_W||max({a,b,c})>MAX_W||origin<1||origin>min({a,b,c})||
           (cipher+prefix).find_first_not_of("abcdefghijklmnopqrstuvwxyz")!=string::npos)
            throw runtime_error("invalid case");
    }
};
struct Observation {
    int hits=-1;
    array<Key,3> orders;
    string text;
};
struct Path {
    const Spec& s;
    Layer a,b,c;
    Message x,y,z,t,cipher,prior,sent,incoming;
    Observation obs;
    Path(const Spec& s) : s(s), a(s.size(),s.a,s.origin-1), b(s.size(),s.b,s.origin-1),
        c(s.size(),s.c,s.origin-1),x(initialize(s.cipher,s.size(),false)),
        y(x),z(x),t(x),cipher(initialize(s.cipher,s.size(),true)),prior(x),sent(x),incoming(x) {
        for(size_t i=0;i<s.prefix.size();i++) {
            incoming[i]=Letters{};
            incoming[i].p[s.prefix[i]-'a']=1;
        }
    }
    void step() {
        a.pass(incoming,y,&sent,&x);
        c.pass(z,cipher,&t,nullptr);
        b.pass(x,t,&y,&z);
    }
    void receive(const Path& other,int offset,int stop,float confidence) {
        int start=max(int(s.prefix.size()),-offset);
        int end=min({s.size(),other.s.size()-offset,stop});
        for(int i=start;i<end;i++) {
            auto &q=incoming[i];
            const auto &m=other.sent[i+offset];
            for(int j=0;j<26;j++) q.p[j]=confidence*m.p[j]+(1-confidence)*prior[i].p[j];
            q.normalize();
        }
    }
    Observation read() const {
        Observation out;
        out.orders={a.key(),b.key(),c.key()};
        out.text=s.cipher;
        for(int i=2;i>=0;i--)out.text=decrypt(out.text,out.orders[i]);
        out.hits=0;
        for(size_t i=0;i<s.prefix.size();i++)out.hits+=s.prefix[i]==out.text[i];
        return out;
    }
};
struct Job {
    Spec p,q;
    int offset,stop;
    float weight;
};
struct Result {
    Observation left,right;
    int shared=0,value=-1;
};
Result solve(const Job& j,int steps) {
    Path a(j.p),b(j.q);
    Result best;
    for(int k=0;k<steps;k++) {
        a.step();b.step();
        if(k>=2 && j.weight>0) {
            a.receive(b,j.offset,j.stop,j.weight);
            b.receive(a,-j.offset,j.stop+j.offset,j.weight);
        }
        if(k%2==0 && k+1<steps) continue;
        auto u=a.read(),v=b.read();
        int shared=0;
        for(int i=max({0,-j.offset,int(j.p.prefix.size()),int(j.q.prefix.size())-j.offset});
            i<min({j.p.size(),j.q.size()-j.offset,j.stop});i++)shared+=u.text[i]==v.text[i+j.offset];
        int value=2*(u.hits+v.hits)+shared;
        if(value>best.value)best={move(u),move(v),shared,value};
    }
    return best;
}
int main(int argc,char**argv) {
    const int steps=argc>1?stoi(argv[1]):32;
    if(steps<1 || steps>200)throw runtime_error("invalid step count");
    vector<Job> jobs;
    Job j;
    while(cin>>j.offset>>j.stop>>j.weight) {
        j.p.read();j.q.read();
        if(abs(j.offset)>MAX_N||j.stop<0||j.stop>MAX_N||j.weight<0||j.weight>1)
            throw runtime_error("invalid coupling");
        jobs.push_back(j);
    }
    vector<Result> results(jobs.size());
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<int(jobs.size());i++)results[i]=solve(jobs[i],steps);
    for(size_t i=0;i<results.size();i++) {
        const auto& r=results[i];
        cout<<i<<" "<<r.left.hits<<" "<<r.right.hits<<" "<<r.shared<<" "<<r.value;
        for(const auto* obs:{&r.left,&r.right}) {
            cout<<" "<<obs->text;
            for(const auto& k:obs->orders){
                cout<<" ";
                for(int v:k)cout<<char('a'+v);
            }
        }
        cout<<"\n";
    }
}
