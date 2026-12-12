// Index exact common substrings for every pair of independent rotated key sets.
// A 12-letter token is an exact base-26 integer. Context is extended exactly
// after reconstructing the two complete candidate strings from their IDs.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
constexpr int MAX_N=512, span=12;
constexpr uint64_t power(int n) { return n ? 26*power(n-1) : 1; }
constexpr uint64_t radix_limit=power(span);
using Key=vector<int>;
struct Candidate {
    int id[3], origin[3];
    string label() const {
        string name;
        for(int i=0;i<3;i++) name+=to_string(id[i]+1)+"@"+to_string(origin[i]+1)+" ";
        return name;
    }
};
vector<Key> keys;
vector<Candidate> bank;
void generate(int n) {
    for(int h=0;h<n;h+=3) {
        int p[]={h,h+1,h+2};
        do {
            for(int i=0;i<int(keys[p[0]].size());i++)
                for(int j=0;j<int(keys[p[1]].size());j++)
                    for(int k=0;k<int(keys[p[2]].size());k++)
                        bank.push_back({{p[0],p[1],p[2]},{i,j,k}});
        } while(next_permutation(p,p+3));
    }
}
vector<string> readings(const string &src) {
    vector<string> out(bank.size());
    #pragma omp parallel for schedule(static)
    for(int v=0;v<int(bank.size());++v) {
        const auto &p=bank[v];
        string s=src,t=src;
        for(int d=2;d>=0;--d) {
            const auto &a=keys[p.id[d]];
            int w=a.size(),r=a[p.origin[d]],cursor=0;
            for(int j:a) for(int i=(j+w-r)%w;i<int(src.size());i+=w) t[i]=s[cursor++];
            s.swap(t);
        }
        out[v]=move(s);
    }
    return out;
}
struct Token {
    uint64_t word;
    uint32_t candidate, start;
    bool operator<(const Token &t) const {return word<t.word;}
};
vector<Token> tokens(const vector<string> &r) {
    int stride=int(r.front().size())-span+1;
    vector<Token> table(stride*r.size());
    #pragma omp parallel for schedule(static)
    for(unsigned i=0;i<r.size();i++) {
        uint64_t v=0;
        for(unsigned j=0;j<r[i].size();j++) {
            v=(26*v+(r[i][j]-'a'))%radix_limit;
            if(j+1>=span) table[i*stride+j+1-span]={v,i,j+1-span};
        }
    }
    // Sort disjoint high-digit buckets using a parallel scatter.
    constexpr int parts=512;
    vector<array<size_t,parts>> counts(64);
    auto part=[](uint64_t w){return w/(radix_limit/parts);};
    #pragma omp parallel for
    for(int h=0;h<64;h++)
        for(size_t i=h*table.size()/64;i<(h+1)*table.size()/64;i++) ++counts[h][part(table[i].word)];
    size_t off[parts+1]={};
    for(int j=0;j<parts;j++) {
        size_t k=off[j];
        for(auto& row:counts){size_t t=row[j];row[j]=k;k+=t;}
        off[j+1]=k;
    }
    vector<Token> sorted(table.size());
    #pragma omp parallel for
    for(int h=0;h<64;h++)
        for(size_t i=h*table.size()/64;i<(h+1)*table.size()/64;i++) sorted[counts[h][part(table[i].word)]++]=table[i];
    #pragma omp parallel for schedule(dynamic)
    for(int j=0;j<parts;j++) sort(sorted.begin()+off[j],sorted.begin()+off[j+1]);
    return sorted;
}
int main() {
    int n; if(!(cin>>n)||n<3||n%3||n>9) throw runtime_error("invalid bank");
    for(int i=0;i<n;++i) {
        int w; if(!(cin>>w)||w<16||w>22) throw runtime_error("invalid width");
        Key k(w);for(int& j:k) if(!(cin>>j))throw runtime_error("short key");
        auto q=k;sort(q.begin(),q.end());
        for(int j=0;j<w;j++)if(q[j]!=j) throw runtime_error("not a permutation");
        keys.push_back(k);
    }
    generate(n);
    string x,y;
    while(cin>>x>>y) {
        for(auto &s:{x,y}) if(s.size()>MAX_N||s.size()<span||s.find_first_not_of("abcdefghijklmnopqrstuvwxyz")!=string::npos) throw runtime_error("invalid input");
        auto a=readings(x),b=readings(y);
        auto u=tokens(a),v=tokens(b);
        size_t matches=0,stretches=0;
        int longest=0;
        string witness;
        for(size_t i=0,j=0;i<u.size() && j<v.size();++i) {
            while(j<v.size() && v[j].word<u[i].word) ++j;
            for(size_t k=j;k<v.size() && v[k].word==u[i].word;k++) {
                const auto& p=a[u[i].candidate];const auto& q=b[v[k].candidate];
                unsigned s=u[i].start,t=v[k].start;
                ++matches;
                if(s&&t&&p[s-1]==q[t-1])continue;
                ++stretches;
                int len=span;
                while(s+len<p.size()&&t+len<q.size()&&p[s+len]==q[t+len]) ++len;
                if(len>longest) {
                    longest=len;
                    witness=bank[u[i].candidate].label()+to_string(s+1)+" | "+bank[v[k].candidate].label()+to_string(t+1)+"\n"+p.substr(s,len)+"\n"+p+"\n"+q+"\n";
                }
            }
        }
        cout<<"pairs "<<bank.size()*bank.size()<<" grams "<<matches<<" stretches "<<stretches<<" longest "<<longest<<"\n"<<witness<<flush;
    }
}
