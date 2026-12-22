// Exact joint counts of pair intersection size and minimum hitting number
// of their union for 3-term progressions. A byte per subset stores its rank.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using Mask=std::uint32_t;
using Count=std::uint64_t;
static int size(Mask w) { return __builtin_popcount(w); }
static int index_of(Mask w) { return __builtin_ctz(w); }

struct Search {
    Mask link[28][28]{};
    Count joint[29][29]{};
    std::vector<Mask> sets;
    std::vector<std::uint8_t> rank;

    explicit Search(int n) : rank(1u<<n) {
        for(int d=1;2*d<n;++d) for(int i=0;i+2*d<n;++i) {
            int j=i+d,k=j+d;
            link[i][j] |= 1u<<k;
            link[i][k] |= 1u<<j;
        }
    }

    void visit(Mask x,Mask available) {
        sets.push_back(x);
        rank[x]=size(x);
        while(available) {
            Mask bit=available & -available;
            available ^= bit;
            Mask next=available;
            for(Mask t=x;t;t&=t-1) next &= ~link[index_of(t)][index_of(bit)];
            visit(x|bit,next);
        }
    }

    void run(int n) {
        visit(0,(1u<<n)-1);
        std::sort(sets.begin(),sets.end());
        // Max over every submask. Free masks were initialized to their sizes.
        for(Mask step=1;step<rank.size();step*=2)
            for(Mask row=0;row<rank.size();row+=2*step)
                for(Mask i=row;i<row+step;++i) rank[i+step]=std::max(rank[i],rank[i+step]);
        std::size_t done=0;
        for(int m=1;m<=n;++m) {
            while(done<sets.size() && sets[done]<(1u<<m)) {
                Mask x=sets[done];
                ++joint[size(x)][0];
                for(std::size_t i=0;i<done;++i) {
                    Mask y=sets[i],u=x|y;
                    joint[size(x&y)][size(u)-rank[u]]+=2;
                }
                ++done;
            }
            int r=rank[(1u<<m)-1];
            std::cout << m << ' ' << r;
            for(int j=0;j<=r;++j) for(int h=0;h<=r-j;++h)
                std::cout << ' ' << joint[j][h];
            std::cout << std::endl;
        }
    }
};

int main(int argc,char **argv) {
    if(argc!=2) return 1;
    int n=std::stoi(argv[1]);
    if(n<1 || n>28) return 1;
    Search(n).run(n);
}
