// C++17. Recover three irregular column permutations from a damaged prefix.
// Read groups from stdin. Two optional arguments override the Madrid prefixes.
// In a supplied crib, ? marks an unknown letter at that position.
// No lookup of historical keys, plaintext endings, or answer files.
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Key = vector<int>; // physical columns, zero based, in readout order
constexpr int MAX_W = 22, MIN_W = 16, MAX_N = 512;
constexpr int MAX_H = (MAX_N + MIN_W - 1) / MIN_W;
constexpr int rounds = 22, balance_steps = 6;
constexpr float noise = .001f, damping = .65f;

struct alignas(64) Letters {
    float p[32]{}; // six unused entries for vectorization

    void normalize() {
        float total = accumulate(p, p + 32, 0.f);
        if (!(total > 0)) throw runtime_error("degenerate letter distribution");
        for (auto &v : p) v /= total;
    }
    float dot(const Letters &other) const {
        float value = 0;
        for (int i = 0; i < 32; ++i) value += p[i] * other.p[i];
        return value;
    }
    void add(float weight, const Letters &other) {
        for (int i = 0; i < 32; ++i) p[i] += weight * other.p[i];
    }
    void mix(const Letters &other) {
        for (int i = 0; i < 32; ++i)
            p[i] = p[i] * (1 - damping) + other.p[i] * damping;
    }
};

using Message = vector<Letters>;

// Unknown positions use the histogram of the supplied letters on this side.
// In particular, the unknown suffix of the crib cannot supply any counts.
Message initialize(const string &known, int n, bool endpoint) {
    Letters freq;
    for (char c : known) if (c != '?') freq.p[c - 'a']++;
    for (int i = 0; i < 26; ++i) freq.p[i] += .01f;
    freq.normalize();
    Message out(n, freq);
    if (endpoint) for (size_t i = 0; i < known.size(); ++i) {
        if (known[i] == '?') continue;
        out[i] = Letters{};
        out[i].p[known[i] - 'a'] = 1;
    }
    return out;
}

// A path chooses one edge for each readout rank k. State t counts the
// long columns already read. The edge emits physical column j at offset s.
struct Edge {
    int k, t, j, s, rows, next;
    float local[MAX_H]{};
    double log_match = 0, weight = 0, marginal = 0;
};

struct Layer {
    int width, extra;
    vector<Edge> edges;
    double penalty[MAX_W]{};
    double assignment[MAX_W][MAX_W]{};

    Layer(int n, int w, int anchor) : width(w), extra(n % w) {
        const int h = n / w;
        for (int k = 0; k < w; ++k)
            for (int t = max(0, k - w + extra); t <= min(k, extra); ++t)
                for (int j = 0; j < w; ++j) {
                    if ((k == anchor) != (j == 0)) continue;
                    bool longer = j < extra;
                    if (longer ? t == extra : k - t == w - extra) continue;
                    edges.push_back({k, t, j, k*h + t, h + longer, t + longer});
                }
    }

    // Forward-backward enforces the length of the ragged last row exactly.
    // Reweighting encourages each physical column to occur once in expectation.
    // This is a relaxation, not enumeration of w! permutations.
    void balance() {
        double peak[MAX_W];
        fill(peak, peak + width, -1e20);
        for (auto &e : edges)
            peak[e.k] = max(peak[e.k], e.log_match - penalty[e.j]);
        for (auto &e : edges)
            e.weight = exp(max(-120., e.log_match - penalty[e.j] - peak[e.k]));

        for (int step = 0; step < balance_steps; ++step) {
            double f[MAX_W+1][MAX_W+1]{}, b[MAX_W+1][MAX_W+1]{}, used[MAX_W]{};
            f[0][0] = b[width][extra] = 1;
            for (auto &e : edges) f[e.k+1][e.next] += f[e.k][e.t] * e.weight;
            double norm = f[width][extra];
            if (!(norm > 0) || !isfinite(norm)) throw runtime_error("invalid path weights");
            for (auto it = edges.rbegin(); it != edges.rend(); ++it) {
                auto &e = *it;
                double suffix = e.weight * b[e.k+1][e.next];
                b[e.k][e.t] += suffix;
                e.marginal = suffix * f[e.k][e.t] / norm;
                used[e.j] += e.marginal;
            }
            if (step + 1 == balance_steps) break;
            double factor[MAX_W];
            for (int j = 0; j < width; ++j) {
                double d = log(max(1.e-24, used[j])) * (extra ? .65 : 1.);
                penalty[j] += d;
                factor[j] = exp(-d);
            }
            for (auto &e : edges) e.weight *= factor[e.j];
        }
        for (auto &row : assignment) fill(row, row + width, 0.);
        for (auto &e : edges) assignment[e.k][e.j] += e.marginal;
    }

    void pass(const Message &left, const Message &right, Message *toLeft, Message *toRight) {
        for (auto &e : edges) {
            double likelihood = 1;
            for (int i = 0; i < e.rows; ++i) {
                e.local[i] = left[e.j+i*width].dot(right[e.s+i]) + noise;
                likelihood *= e.local[i];
            }
            e.log_match = log(likelihood);
        }
        balance();
        Message a(left.size()), b(right.size());
        for (auto &e : edges) for (int i = 0; i < e.rows; ++i) {
            // Remove this position's own compatibility before sending it a message.
            float weight = e.marginal / e.local[i];
            int x = e.j + i*width, y = e.s + i;
            if (toLeft) a[x].add(weight, right[y]);
            if (toRight) b[y].add(weight, left[x]);
        }
        for (size_t i = 0; i < left.size(); ++i) {
            if (toLeft) { a[i].normalize(); (*toLeft)[i].mix(a[i]); }
            if (toRight) { b[i].normalize(); (*toRight)[i].mix(b[i]); }
        }
    }

    // Greedy one-to-one projection. Only genuine permutations are scored.
    Key key() const {
        Key order(width, -1);
        bool taken[MAX_W]{};
        for (int count = 0; count < width; ++count) {
            int rank = -1, col = -1;
            double best = -1;
            for (int k = 0; k < width; ++k) if (order[k] < 0)
                for (int j = 0; j < width; ++j)
                    if (!taken[j] && assignment[k][j] > best) {
                        rank = k; col = j; best = assignment[k][j];
                    }
            if (rank == -1) throw runtime_error("invalid assignment");
            order[rank] = col;
            taken[col] = true;
        }
        return order;
    }
};

string decrypt(const string &s, const Key &order) {
    string result(s.size(), '?');
    size_t i = 0;
    for (int j : order)
        for (size_t pos = j; pos < s.size(); pos += order.size()) result[pos] = s[i++];
    return result;
}

#ifndef MZV_LAYERS_ONLY
struct Job { int a, b, c, anchor, variant; };
struct Result {
    int matches = -1;
    array<Key,3> keys;
    string text;
};

Result search(const string &crib, const string &cipher, const Job &job) {
    int n = int(cipher.size());
    Layer a(n, job.a, job.anchor), b(n, job.b, job.anchor), c(n, job.c, job.anchor);
    Message plain = initialize(crib, n, true), crypt = initialize(cipher, n, true);
    Message aOut = initialize(crib, n, false), bIn = aOut;
    Message cIn = initialize(cipher, n, false), bOut = cIn;
    Result best;
    for (int round = 0; round < rounds; ++round) {
        a.pass(plain, bIn, nullptr, &aOut);
        c.pass(bOut, crypt, &cIn, nullptr);
        b.pass(aOut, cIn, &bIn, &bOut);
        array<Key,3> k{a.key(), b.key(), c.key()};
        string s = decrypt(decrypt(decrypt(cipher, k[2]), k[1]), k[0]);
        int hits = 0;
        for (size_t i = 0; i < crib.size(); ++i) hits += crib[i] == s[i];
        if (hits > best.matches) best = {hits, k, s};
    }
    return best;
}

int main(int argc, char **argv) {
    // Madrid, editorial reading without accents, only through POVSTANIE.
    const string first = "naslovenskunietvobeccslaleboceskychvojsk";
    const string rest = "sulentlupyzaskodnikovazavedenislovaciktorymceskiagentinahovorilizeideopovstanie";
    if (argc != 1 && argc != 3)
        throw runtime_error("usage: recover [prefix1 prefix2] < groups.txt");
    const string crib[] = {argc == 3 ? argv[1] : first + rest,
                           argc == 3 ? argv[2] : first + "x" + rest};
    for (const string &prefix : crib)
        if (prefix.empty() || prefix.find_first_not_of("abcdefghijklmnopqrstuvwxyz?") != string::npos)
            throw runtime_error("expected a lowercase ASCII prefix with optional ? wildcards");
    string g, cipher, marker;
    int count = 0;
    while (cin >> g) {
        if (g.size() != 5 || g.find_first_not_of("abcdefghijklmnopqrstuvwxyz") != string::npos)
            throw runtime_error("expected five lowercase letters per group");
        if (++count == 9) marker = g;
        else cipher += g;
    }
    if (cipher.size() < max(crib[0].size(), crib[1].size()) || cipher.size() > MAX_N)
        throw runtime_error("unsupported length");
    vector<Job> jobs;
    for (int v : {0, 1})
        for (int i = MIN_W; i <= MAX_W; ++i)
            for (int j = MIN_W; j <= MAX_W; ++j)
                for (int k = MIN_W; k <= MAX_W; ++k)
                    for (int t = 0; t < min({i, j, k}); ++t) jobs.push_back({i,j,k,t,v});
    vector<Result> results(jobs.size());
    #ifdef _OPENMP
    #pragma omp parallel for schedule(dynamic, 4)
    #endif
    for (int i = 0; i < int(jobs.size()); ++i)
        results[i] = search(crib[jobs[i].variant], cipher, jobs[i]);

    vector<int> ranking(jobs.size());
    iota(ranking.begin(), ranking.end(), 0);
    stable_sort(ranking.begin(), ranking.end(), [&](int a, int b) {
        return results[a].matches > results[b].matches;
    });
    const auto &winner = results[ranking[0]];
    const auto &job = jobs[ranking[0]];
    cout << "jobs " << jobs.size() << " marker " << marker << " anchor " << job.anchor+1
         << " hits " << winner.matches << "/" << count_if(crib[job.variant].begin(), crib[job.variant].end(),
                                    [](char c){ return c != '?'; })
         << " next " << results[ranking[1]].matches << "\n";
    for (const Key &key : winner.keys) {
        cout << "order";
        for (int j : key) cout << " " << j+1;
        cout << "\n";
    }
    cout << winner.text << "\n";
}
#endif
