// Search on [178] skipping step 33 and residue set {0,2,5,8,10} mod 11.
// The bit-gather tables and their basis check follow seeds.cpp.
#include <cstdio>
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <thread>
#include <utility>
#include <vector>

using Word = unsigned __int128;
using Count = std::uint64_t;
using Location = std::pair<int, int>;
constexpr int max_half = 91;
constexpr int split = 14;
std::uint16_t gather[5][65536];

void require(bool ok) {
    if (!ok) {
        std::cerr << "Verification failed\n";
        std::abort();
    }
}

// For j=1..4, output bit d-1 is input bit j*d-1 for 1 <= d <= 16.
// The chunks have lengths 16, 16, 15, 16 respectively. For j=3,
// the final (sixteenth) sample is at bit 47.
inline unsigned sample(Word x, int j) {
    if (j == 1) return unsigned(x) & 65535;
    if (j == 2) return gather[2][x & 65535] | (gather[2][(x >> 16) & 65535] << 8);
    if (j == 3) return gather[3][x & 32767] | (gather[3][(x >> 15) & 32767] << 5)
                         | (gather[3][(x >> 30) & 32767] << 10)
                         | ((unsigned(x >> 47) & 1) << 15);
    return gather[4][x & 65535] | (gather[4][(x >> 16) & 65535] << 4)
           | (gather[4][(x >> 32) & 65535] << 8) | (gather[4][(x >> 48) & 65535] << 12);
}

void prepare() {
    for (int j = 1; j <= 4; ++j)
        for (int x = 0; x < 65536; ++x)
            for (int d = 1; j*d <= 16; ++d)
                gather[j][x] |= ((x >> (j*d-1)) & 1) << (d-1);
    for (int j = 1; j <= 4; ++j)
        for (int bit = 0; bit < max_half; ++bit) {
            unsigned expected = 0;
            for (int d = 1; d <= 16; ++d)
                if (bit == j*d-1) expected |= 1u << (d-1);
            require(sample(Word(1) << bit, j) == expected);
        }
}

constexpr int half_size = 89;
bool ignored(int a, int d) {  // zero-based start
    unsigned mask = 0;
    for (int j = 0; j < 5; ++j) mask |= 1U << ((a+1+j*d) % 11);
    return mask == 1317; // 1 + 4 + 32 + 256 + 1024
}
struct Edge { Word even, odd; int last; };

struct Search {
    std::vector<Edge> tests;
    unsigned allowed[half_size]{};
    int order[half_size]{};
    std::vector<Word> avoid[half_size][2];
    Count fixed = 0, nodes = 0, partial = 0;
    Search() {
        int rank[half_size];
        for (int i = 0; i < half_size; ++i) {
            order[i] = 44+(i%2 ? (i+1)/2 : -i/2);
            rank[order[i]] = i;
        }
        // Low bit of a finished prefix corresponds to its last position.
        for (int d = 1; d <= 44; ++d)
            for (int a = 0; a+4*d < 178; ++a) {
                if (d == 33 || ignored(a,d)) {
                    if (!(a%2) && !(d%2))
                        allowed[(a+4*d)/2] |= 1U << (d/2-1);
                    continue;
                }
                Word even=0, odd=0;
                int last=-1;
                for (int i = a; i <= a+4*d; i+=d) {
                    if (i%2) {
                        odd |= Word(1) << (i/2);
                        last = std::max(last,rank[i/2]);
                    } else even |= Word(1) << (88-i/2);
                }
                if (last >= 0)
                    tests.push_back({even,odd^(Word(1)<<order[last]),last});
            }
    }
    void complete(int pos, Word odd) {
        ++nodes;
        if (pos == half_size) {
            std::cerr << "Unexpected survivor\n";
            std::abort();
        }
        for (int c=0;c<=1;++c) {
            Word wrong=c ? ~odd : odd;
            bool ok=true;
            for (Word edge:avoid[pos][c]) if (!(edge & wrong)) {ok=false;break;}
            if (ok) complete(pos+1,odd|(Word(c)<<order[pos]));
        }
    }
    void fill(Word even) {
        ++fixed;
        for (auto &row:avoid) for (auto &v:row) v.clear();
        for (auto e:tests) {
            if (!(e.even & even)) avoid[e.last][0].push_back(e.odd);
            if (!(e.even & ~even)) avoid[e.last][1].push_back(e.odd);
        }
        complete(0,0);
    }
    void visit(Word x,int k) {
        ++partial;
        if (k==half_size) { fill(x); return; }
        unsigned valid=((1U<<(k/4))-1)&~allowed[k];
        unsigned a=sample(x,1),b=sample(x,2),c=sample(x,3),d=sample(x,4);
        unsigned one=a&b&c&d&valid;
        unsigned zero=~(a|b|c|d)&valid&65535;
        for (int h=17;h<=k/4;++h) if (valid & (1U<<(h-1))) {
            Word s=x>>(h-1),t=x>>(2*h-1),u=x>>(3*h-1),v=x>>(4*h-1);
            one |= unsigned(s&t&u&v)&1;
            zero |= unsigned(~(s|t|u|v))&1;
        }
        if (!one) visit(x*2+1,k+1);
        if (!zero) visit(x*2,k+1);
    }
    Count accepted=0;
    void job(unsigned x) {
        for (int h=1; h<=3; ++h) {
            unsigned both = x, neither = ~x;
            for(int j=1; j<=4; ++j) {
                both &= x >> (j*h);
                neither &= ~(x >> (j*h));
            }
            // No ignored test here since 2h is 2, 4 or 6.
            if ((both|neither)&((1U<<(split-4*h))-1)) return;
        }
        ++accepted;
        visit(x,split);
    }
};
int main(int argc,char **argv) {
    require(argc==2);
    int jobs=std::atoi(argv[1]);
    require(1<=jobs && jobs<=64);
    prepare();
    std::atomic<unsigned> next{0};
    std::vector<Search> work(jobs);
    std::vector<std::thread> threads;
    for (int i=0;i<jobs;++i) threads.emplace_back([&,i]{
        while (true) {
            unsigned x=next++;
            if (x>=8192) break;
            if (!(x%512)) std::cerr<<"Job "<<x<<" of 8192\n";
            work[i].job(x);
        }
    });
    for (auto &t:threads) t.join();
    Count partial=0,fixed=0,nodes=0,accepted=0;
    for (auto &s:work) {accepted+=s.accepted;partial+=s.partial;fixed+=s.fixed;nodes+=s.nodes;}
    require(accepted == 4222 && fixed == 81888);
    require(partial == 4328935307ULL && nodes == 365810954ULL);
    std::cout<<"Prefixes "<<partial<<", fixed "<<fixed<<", completion nodes "<<nodes<<"\n";
    std::cout<<"No surviving completion\n";
}
