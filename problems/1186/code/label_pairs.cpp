// Enumeration for proofs/labels.md. Compile with -O3 -std=c++17 -pthread.
// The bit sampling routines through prepare() are from off_label.cpp.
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

int label_at(int end, int step) { // one-based
    int power=1;
    while (step%11==0) {step/=11;power*=11;}
    int s=step%11;
    return 1+11*(std::min(s,11-s)-1)+(end/power-2*step+1100)%11;
}

constexpr int half=89, base=2*half, limit=250;
struct Rule { Word first, rest; int last, label; };
struct Forbidden { Word bits; int label; };
struct Inputs {
    unsigned allowed[56][half]{};
    int by_step[half][23]{};
    int rank[half]{};
    std::vector<Rule> rules;
    Inputs() {
        for(int i=0;i<half;i++) rank[44+(i%2?(i+1)/2:-i/2)]=i;
        for(int end=5;end<=base;++end) for(int d=1;4*d<end;++d) {
            int b=label_at(end,d);
            if(end%2 && d%2==0) {
                int k=end/2, h=d/2;
                by_step[k][h]=b;
                allowed[b][k]|=1u<<(h-1);
                continue;
            }

            Word first=0, rest=0;
            int last=-1;
            for(int j=0;j<=4;++j) {
                int i=end-j*d;
                if(i%2) first|=Word(1)<<(88-i/2);
                else {
                    int r=rank[i/2-1];
                    rest|=Word(1)<<r;
                    last=std::max(last,r);
                }
            }
            require(last>=0);
            rules.push_back({first,rest^(Word(1)<<last),last,b});
        }
    }
};

// The first present label is stored in a, then b. Zero denotes a free slot.
struct Pair {
    int a=0, b=0;
    bool add(int tag) {
        if(tag==a || tag==b) return true;
        if(!a) {a=tag;return true;}
        if(!b) {b=tag;return true;}
        return false;
    }
    int key() const {return 56*std::min(a,b)+std::max(a,b);}
};
struct Record {
    Count count=0;
    std::string example;
    void save(const std::string& w) {
        if(example.empty() || w<example) example=w;
    }
};
using Table=std::map<std::pair<int,int>,Record>;
struct Run {
    const Inputs& in;
    Count prefixes=0,fixed_count=0,nodes=0;
    Word fixed_word=0;
    std::vector<Forbidden> ban[half][2];
    Table result;
    Run(const Inputs& data):in(data) {}
    void extend(std::string& w,Pair tags) {
        int n=int(w.size());
        require(n<limit);
        auto &r=result[{tags.key(),n}];
        ++r.count;
        r.save(w);
        for(char c:{'0','1'}) {
            Pair more=tags;
            bool valid=true;
            for(int d=1;4*d<=n;++d) if(w[n-d]==c && w[n-2*d]==c &&
                                     w[n-3*d]==c && w[n-4*d]==c &&
                                     !more.add(label_at(n+1,d))) {
                valid=false;break;
            }
            if(valid) {w+=c;extend(w,more);w.pop_back();}
        }
    }
    void leaf(Word other,Pair tags) {
        std::string w;
        for(int i=0;i<half;++i) {
            w+=char('0'+((fixed_word>>(88-i))&1));
            w+=char('0'+((other>>in.rank[i])&1));
        }
        extend(w,tags);
    }
    template<bool full>
    void finish(int pos,Word x,Pair tags) {
        ++nodes;
        if(pos==half) {leaf(x,tags);return;}
        for(int c=0;c<2;++c) {
            Pair now=tags;
            Word wrong=c?~x:x;
            bool ok=true;
            for(const auto& e:ban[pos][c]) if(!(wrong&e.bits)) {
                if(full || !now.add(e.label)) {ok=false;break;}
            }
            if(ok) finish<full>(pos+1,x|(Word(c)<<pos),now);
        }
    }
    void fill(Word x,Pair tags) {
        ++fixed_count;
        fixed_word=x;
        for(auto& row:ban) for(auto& v:row) v.clear();
        for(const auto& e:in.rules) if(e.label!=tags.a && e.label!=tags.b) {
            if(!(e.first&x)) ban[e.last][0].push_back({e.rest,e.label});
            if(!(e.first&~x)) ban[e.last][1].push_back({e.rest,e.label});
        }
        if(tags.b) finish<true>(0,0,tags);
        else finish<false>(0,0,tags);
    }
    template<bool full>
    void visit(Word x,int k,Pair tags) {
        ++prefixes;
        if(k==half) {fill(x,tags);return;}
        unsigned valid=((1u<<(k/4))-1)&~(in.allowed[tags.a][k]|in.allowed[tags.b][k]);
        unsigned a=sample(x,1),t=sample(x,2),c=sample(x,3),d=sample(x,4);
        unsigned one=a&t&c&d&valid,zero=~(a|t|c|d)&valid&65535;
        for(int h=17;h<=k/4;++h) {
            Word u=x>>(h-1),v=x>>(2*h-1),w=x>>(3*h-1),z=x>>(4*h-1);
            one|=(unsigned(u&v&w&z)&1)<<(h-1);
            zero|=(unsigned(~(u|v|w|z))&1)<<(h-1);
        }
        one&=valid; zero&=valid;
        for(int bit=0;bit<2;++bit) {
            unsigned mask=bit?one:zero;
            if(!mask) visit<full>(x*2+bit,k+1,tags);
            else if(!full) {
                Pair more=tags;
                while(mask && more.add(in.by_step[k][1+__builtin_ctz(mask)]))
                    mask&=mask-1;
                if(mask) continue;
                if(more.b) visit<true>(x*2+bit,k+1,more);
                else visit<false>(x*2+bit,k+1,more);
            }
        }
    }
    void job(unsigned x) {
        Pair tags;
        for(int k=4;k<split;k++) for(int h=1;4*h<=k;++h) {
            unsigned y=x>>(split-1-k);
            unsigned m=y&(y>>h)&(y>>(2*h))&(y>>(3*h))&(y>>(4*h));
            unsigned z=y|(y>>h)|(y>>(2*h))|(y>>(3*h))|(y>>(4*h));
            if(((m|~z)&1) && !tags.add(in.by_step[k][h])) return;
        }
        if(tags.b) visit<true>(x,split,tags);
        else visit<false>(x,split,tags);
    }
};
int main(int argc,char** argv) {
    require(argc==2);
    int jobs=std::atoi(argv[1]);
    require(1<=jobs && jobs<=64);
    prepare();
    Inputs in;
    std::atomic<int> next{0};
    std::vector<Run> runs;
    runs.reserve(jobs);
    for(int i=0;i<jobs;++i) runs.emplace_back(in);
    std::vector<std::thread> threads;
    for(int i=0;i<jobs;++i) threads.emplace_back([&,i]{
        while(true) {
            int x=next++;
            if(x>=8192) break;
            if(x%128==0) std::cerr<<x<<" / 8192\n";
            runs[i].job(x);
        }
    });
    for(auto& t:threads)t.join();
    Count partial=0,fixed=0,nodes=0;
    std::map<std::pair<int,int>,Record> total;
    for(auto& r:runs) {
        partial+=r.prefixes;fixed+=r.fixed_count;nodes+=r.nodes;
        for(auto& z:r.result) {
            auto& out=total[z.first];
            out.count+=z.second.count;out.save(z.second.example);
        }
    }
    std::cout<<"prefixes "<<partial<<" first "<<fixed<<" second "<<nodes<<"\n";
    for(auto& z:total)
        std::cout<<z.first.first/56<<" "<<z.first.first%56<<" "<<z.first.second<<" "<<z.second.count<<" "
                 <<z.second.example<<"\n";
}
