// C++17. Test reuse of nine recovered column orders. Input from analyze.py.
// The model sees only the external Slovak sample, never the control answers.
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <numeric>
#include <random>

using namespace std;
constexpr int MAX_N = 512, K = 9;
using Key = vector<int>;
using Text = array<unsigned char, MAX_N>;
using Route = array<unsigned short, MAX_N>;
double score[26][26][26]{};
Key keys[K];

void train(const string& s) {
    double uni[26]{}, di[26][26]{};
    for (int i=0; i<int(s.size()); ++i) {
        int c=s[i]-'a';
        ++uni[c];
        if (i>=1) ++di[s[i-1]-'a'][c];
        if (i>=2) ++score[s[i-2]-'a'][s[i-1]-'a'][c];
    }
    for (int a=0; a<26; ++a) for (int b=0; b<26; ++b) for (int c=0; c<26; ++c) {
        double base=(uni[c]+1)/(s.size()+26);
        double pair=(di[b][c]+20*base)/(uni[b]+20);
        double tri=(score[a][b][c]+12*pair)/(di[a][b]+12);
        score[a][b][c]=log(.20+.80*tri/base);
    }
}

// Order is the list of physical column numbers in readout order, zero based.
// Anchor r makes the column with readout rank r+1 the first physical column.
struct Layer {
    int id, anchor;
    Route route{};
    Layer(int k, int r, int n) : id(k), anchor(r) {
        int offset=0, w=keys[k].size();
        for (int j:keys[k])
            for (int pos=(j-keys[k][r]+w)%w; pos<n; pos+=w)
                route[pos]=offset++;
        if (offset!=n) throw logic_error("incomplete route");
    }
    void apply(const Text& src, Text& dst, int n) const {
        for (int i=0; i<n; ++i) dst[i]=src[route[i]];
    }
    string label() const { return to_string(id+1)+"@"+to_string(anchor+1); }
};

struct Best {
    double value=-1e30;
    long long count=0;
    string tag, text;
    void consider(const Text& s, int n, const string& prefix, const Layer& a,
                  const Layer& b, const Layer& c) {
        ++count;
        double v=0;
        for (int i=2; i<n; ++i) v+=score[s[i-2]][s[i-1]][s[i]];
        v/=sqrt(double(n-2));
        if (v<=value) return;
        value=v;
        tag=prefix+" "+a.label()+" "+b.label()+" "+c.label();
        text.clear();
        for (int i=0; i<n; ++i) text+=char(s[i]+'a');
    }
    void combine(const Best& b) {
        auto total=count+b.count;
        if (b.value>value) *this=b;
        count=total;
    }
};

struct Sample {
    string label, cipher;
    // family -1 permits any ordered triple including repeated keys.
    // family 0..2 uses each key from one original triple exactly once.
    int family;
};
Best scan(const Sample& sample, int outer=-1) {
    int n=int(sample.cipher.size());
    vector<Layer> layers;
    Text input, x, y, z;
    for (int i=0; i<n; ++i) input[i]=sample.cipher[i]-'a';
    for (int j=0; j<K; ++j) if (sample.family<0 || j/3==sample.family)
        for (int r=0; r<int(keys[j].size()); ++r) layers.emplace_back(j,r,n);
    Best best;
    for (const auto& c:layers) {
        if (outer>=0 && c.id!=outer) continue;
        c.apply(input,x,n);
        for (const auto& b:layers) {
            if (sample.family>=0 && b.id==c.id) continue;
            b.apply(x,y,n);
            for (const auto& a:layers) {
                if (sample.family>=0 && (a.id==c.id || a.id==b.id)) continue;
                a.apply(y,z,n);
                best.consider(z,n,sample.label,a,b,c);
            }
        }
    }
    return best;
}

void run(const string& id, const string& test, const vector<Sample>& tasks, bool verbose) {
    vector<Best> results(tasks.size()==1 ? K : tasks.size());
    #pragma omp parallel for schedule(dynamic)
    for (int i=0; i<int(results.size()); ++i)
        results[i]=tasks.size()==1 ? scan(tasks[0],i) : scan(tasks[i]);
    Best high;
    for (const auto& item:results) high.combine(item);
    cout<<id<<" "<<test<<" "<<high.count<<" "<<fixed<<setprecision(3)<<high.value
        <<" "<<high.tag<<'\n';
    if (verbose) cout<<high.text<<'\n';
    cout.flush();
}

// Restrict two layers to known cyclic orders at a common anchor. Let the third
// vary freely at that anchor. Each job is a single, bounded annealing run.
struct Job {int a,b,anchor,w,slot;};

void flex(const string& id, const string& body, bool verbose) {
    vector<Job> jobs;
    for (int a=0; a<K; ++a) for (int b=0; b<K; ++b)
        for (int w=16; w<=22; ++w)
            for (int r=0; r<min({w,int(keys[a].size()),int(keys[b].size())}); ++r)
                for (int slot=0; slot<3; ++slot) jobs.push_back({a,b,r,w,slot});
    const int n=body.size(), steps=2400;
    Text input;
    for (int i=0; i<n; ++i) input[i]=body[i]-'a';
    vector<Best> results(jobs.size());
    #pragma omp parallel for schedule(dynamic,8)
    for (int ix=0; ix<int(jobs.size()); ++ix) {
        const auto [ka,kb,r,w,slot]=jobs[ix];
        Layer a(ka,r,n), b(kb,r,n);
        // a and b follow encryption order. Precompute the fixed routes.
        Text source=input, tmp, result;
        Route route{};
        if (slot==0) { b.apply(input,tmp,n); a.apply(tmp,source,n); }
        if (slot==1) { b.apply(input,source,n); route=a.route; }
        if (slot==2) for (int j=0; j<n; ++j) route[j]=b.route[a.route[j]];
        mt19937 gen(1234567U+ix);
        array<int,22> key{}, winner{};
        iota(key.begin(),key.begin()+w,0);
        for (int j=1; j<w; ++j) swap(key[j],key[gen()%(j+1)]);
        swap(key[r],*find(key.begin(),key.begin()+w,0));
        Best& high=results[ix];
        double current=-1e30;
        for (int s=0; s<steps; ++s) {
            auto q=key;
            int x=gen()%w, y=gen()%(w-1);
            if (y>=x) ++y;
            if (x>y) swap(x,y);
            unsigned move=gen()%10;
            if (move<6) swap(q[x],q[y]);
            else if (move<9) rotate(q.begin()+x,q.begin()+x+1+gen()%(y-x),q.begin()+y+1);
            else reverse(q.begin()+x,q.begin()+y+1);
            if (q[r]!=0) swap(q[r],*find(q.begin(),q.begin()+w,0));
            int cursor=0;
            for (int j=0; j<w; ++j)
                for (int i=q[j]; i<n; i+=w) tmp[i]=source[cursor++];
            if (slot==0) copy_n(tmp.begin(),n,result.begin());
            else for (int j=0; j<n; ++j) result[j]=tmp[route[j]];
            double value=0;
            for (int i=2; i<n; ++i) value+=score[result[i-2]][result[i-1]][result[i]];
            double temperature=.15+4.*(steps-s)/steps;
            if (value>=current || value-current>temperature*log((gen()+.5)/4294967296.)) {
                key=q;
                current=value;
                if (value>high.value) {
                    high.value=value;
                    winner=key;
                    high.text.assign(result.begin(),result.begin()+n);
                }
            }
        }
        high.value/=sqrt(double(n-2));
        high.count=steps;
        high.tag="free"+to_string(slot+1)+" "+a.label()+" "+b.label()+" order";
        for (int j=0; j<w; ++j) high.tag+=" "+to_string(winner[j]+1);
    }
    Best best;
    for (const auto& result:results) best.combine(result);
    cout<<id<<" flex "<<best.count<<" "<<fixed<<setprecision(3)<<best.value<<" "<<best.tag<<'\n';
    if (verbose) {
        for (auto& c:best.text) c=char(c+'a');
        cout<<best.text<<'\n';
    }
    cout.flush();
}

int main(int argc, char** argv) {
    bool verbose=argc==2 && string(argv[1])=="--text";
    string corpus;
    if (!(cin>>corpus) || corpus.size()<10000 || corpus.find_first_not_of("abcdefghijklmnopqrstuvwxyz")!=string::npos)
        throw runtime_error("invalid language sample");
    train(corpus);
    for (auto& k:keys) {
        int w;
        if (!(cin>>w) || w<1 || w>22) throw runtime_error("bad width");
        k.resize(w);
        for (int& j:k) if (!(cin>>j)) throw runtime_error("missing column");
        Key sorted=k;
        sort(sorted.begin(),sorted.end());
        for (int j=0; j<w; ++j) if (sorted[j]!=j) throw runtime_error("bad key");
    }
    string id, raw;
    int extended;
    while (cin>>id>>extended>>raw) {
        if (raw.size()>MAX_N || raw.size()<80 || raw.size()%5 ||
            raw.find_first_not_of("abcdefghijklmnopqrstuvwxyz")!=string::npos)
            throw runtime_error("bad ciphertext");
        string body=raw.substr(0,40)+raw.substr(45);
        run(id,"mix",{{"g9",body,-1}},verbose);
        flex(id,body,verbose);
        if (!extended) continue;
        vector<Sample> frames, parts;
        for (int f=0; f<3; ++f) {
            frames.push_back({"raw",raw,f});
            for (int pos=0; pos<int(raw.size()); pos+=5)
                frames.push_back({"g"+to_string(pos/5+1),raw.substr(0,pos)+raw.substr(pos+5),f});
            if (extended==2) {
                // Both possible sides of each cut, plus alternating blocks.
                for (int cut=85; cut<=int(body.size())-85; ++cut) {
                    parts.push_back({"left"+to_string(cut),body.substr(0,cut),f});
                    parts.push_back({"right"+to_string(cut),body.substr(cut),f});
                }
                for (int block=1; block<=50; ++block) {
                    string half[2];
                    for (int i=0; i<int(body.size()); ++i) half[(i/block)%2]+=body[i];
                    for (int h:{0,1})
                        parts.push_back({"alt"+to_string(block)+"-"+to_string(h),half[h],f});
                }
            }
        }
        run(id,"frame",frames,verbose);
        if (!parts.empty()) run(id,"split",parts,verbose);
    }
}
