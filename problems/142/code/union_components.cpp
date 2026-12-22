// Largest component of the triples in the actual union, for every n <= N.
// Split the subset transform into high and low coordinates to cap memory.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using Mask = std::uint32_t;
using Count = std::uint64_t;
using Hist = std::array<Count,32>;
static int index_of(Mask x) { return __builtin_ctz(x); }
static int size(Mask x) { return __builtin_popcount(x); }
static Mask first(Mask x) { return x & -x; }

struct Search {
    Mask link[31][31]{};
    Hist span[32]{}, matching[32]{};
    int n,low;
    Mask base;
    std::vector<std::vector<Mask>> lists;
    explicit Search(int n, int low) : n(n),low(low),base(1u<<low),lists(1u<<(n-low)) {
        for(int i=0;i<n;++i) for(int j=0;j<n;++j) if(i!=j) {
            for(int z : {2*i-j, 2*j-i, (i+j)%2 ? -1 : (i+j)/2})
                if(0<=z && z<n) link[i][j] |= Mask(1)<<z;
        }
    }

    void visit(Mask x, Mask available) {
        lists[x>>low].push_back(x&(base-1));
        while(available) {
            Mask bit=first(available);
            available ^= bit;
            Mask next=available;
            for(Mask t=x;t;t&=t-1) next &= ~link[index_of(bit)][index_of(t)];
            visit(x|bit,next);
        }
    }

    // Extract the components of the hypergraph on w. Whenever two points
    // are scanned together, append every third point completing a triple.
    void record(Mask w, Count weight) {
        if(!(w&1) || !weight) return;
        int length=32-__builtin_clz(w);
        int largest=0, edges=0;
        Mask left=w;
        while(left && (largest<=3 || size(left)>largest)) {
            Mask seen=first(left), todo=seen;
            while(todo) {
                int i=index_of(todo);
                todo &= todo-1;
                Mask extra=0;
                for(Mask t=left & ~seen;t;t&=t-1) {
                    int j=index_of(t);
                    Mask partners=link[i][j] & left;
                    if(partners) extra |= partners | (Mask(1)<<j);
                }
                todo |= extra & ~seen;
                seen |= extra;
            }
            left ^= seen;
            int s=size(seen);
            if(s==3) ++edges;
            if(s>=3) largest=std::max(largest,s);
        }
        span[length][largest]+=weight;
        if(largest<=3) matching[length][edges]+=weight;
    }

    void run() {
        visit(0,(1u<<n)-1);
        std::vector<Mask> ways(base);
        std::vector<Count> sums(base);
        for(Mask h=0;h<lists.size();++h) {
            std::fill(sums.begin(),sums.end(),0);
            for(Mask sub=h;;sub=(sub-1)&h) {
                std::fill(ways.begin(),ways.end(),0);
                for(Mask part=sub;;part=(part-1)&sub) {
                    for(auto l:lists[part]) ++ways[l];
                    if(!part) break;
                }
                // ways[l] counts free subsets of (sub,l) after this transform.
                for(Mask step=1;step<base;step*=2)
                    for(Mask row=0;row<base;row+=2*step)
                        for(Mask i=row;i<row+step;++i) ways[i+step]+=ways[i];
                Count sign=(size(h^sub)&1) ? Count(-1) : 1;
                for(Mask i=0;i<base;++i) sums[i]+=sign*ways[i]*ways[i];
                if(!sub) break;
            }
            // Invert on the low coordinates. Intermediate values are
            // computed modulo 2^64. Final counts fit since 4^N < 2^64.
            for(Mask step=1;step<base;step*=2)
                for(Mask row=0;row<base;row+=2*step)
                    for(Mask i=row;i<row+step;++i) sums[i+step]-=sums[i];
            for(Mask l=1;l<base;l+=2) record((h<<low)|l,sums[l]);
            int length=h ? low+32-__builtin_clz(h) : low;
            if((h+1)&h) continue;
            for(int m=h ? length : 1;m<=length;++m) {
                Hist a{},b{};
                a[0]=b[0]=1; // empty union
                for(int d=1;d<=m;++d) for(int i=0;i<=m;++i) {
                    a[i]+=span[d][i]*(m-d+1);
                    b[i]+=matching[d][i]*(m-d+1);
                }
                assert(b[0]==a[0]);
                std::cout << m;
                for(int i=0;i<=m;++i) std::cout << ' ' << a[i];
                for(int i=0;i<=m/3;++i) std::cout << ' ' << b[i];
                std::cout << std::endl;
            }
        }
    }
};

int main(int argc,char **argv) {
    if(argc!=3) return 1;
    int n=std::stoi(argv[1]), low=std::stoi(argv[2]);
    if(n<1 || n>31 || low<1 || low>std::min(n,23) || n-low>15) return 1;
    Search(n,low).run();
}
