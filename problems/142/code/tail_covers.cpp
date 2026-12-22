// Exclusive covers conditional on overlap at least log_2(F)/4 for triples.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using Mask=std::uint32_t;
using Count=std::uint64_t;
static int size(Mask w) { return __builtin_popcount(w); }
static int index_of(Mask w) { return __builtin_ctz(w); }

struct Item { Mask set, blocked; };

struct Search {
    Mask link[29][29]{};
    Count joint[30][30]{};
    std::vector<Item> sets;

    explicit Search(int n) {
        for(int i=0;i<n;++i) for(int j=0;j<n;++j) if(i!=j) {
            for(int z : {2*i-j, 2*j-i, (i+j)%2 ? -1 : (i+j)/2})
                if(0<=z && z<n) link[i][j] |= Mask(1)<<z;
        }
    }

    void visit(Mask x,Mask available,Mask blocked) {
        sets.push_back({x,blocked});
        while(available) {
            Mask bit=available & -available;
            available ^= bit;
            Mask next=blocked;
            for(Mask t=x;t;t&=t-1) next |= link[index_of(t)][index_of(bit)];
            visit(x|bit,available & ~next,next);
        }
    }

    // Remaining conflicts are a graph on p. Delete one endpoint
    // of the first edge, retaining y in full in both branches.
    int cover(Mask p,Mask y) const {
        for(Mask u=p;u;u&=u-1)
            for(Mask v=u&(u-1);v;v&=v-1)
                if(link[index_of(u)][index_of(v)]&y)
                    return 1+std::min(cover(p^(u & -u),y),cover(p^(v & -v),y));
        return 0;
    }

    void record(Item x,Item y) {
        Mask p=x.set & ~y.set;
        int forced=size(p & y.blocked);
        int extra=cover(p & ~y.blocked,y.set);
        ++joint[forced][extra];
    }

    void run(int n) {
        visit(0,(1u<<n)-1,0);
        int threshold=0;
        while((Count(1)<<(4*threshold))<sets.size()) ++threshold;
        for(std::size_t i=0;i<sets.size();++i) {
            Item x=sets[i];
            if(size(x.set)<threshold) continue;
            ++joint[0][0];
            for(std::size_t j=0;j<i;++j) {
                Item y=sets[j];
                if(size(x.set & y.set)<threshold) continue;
                record(x,y);
                record(y,x);
            }
        }
        std::cout << n << ' ' << threshold;
        for(int i=0;i<=n;++i) for(int j=0;j<=n-i;++j)
            if(joint[i][j]) std::cout << ' ' << i << ' ' << j << ' ' << joint[i][j];
        std::cout << std::endl;
    }
};

int main(int argc,char **argv) {
    if(argc!=3) return 1;
    int start=std::stoi(argv[1]), stop=std::stoi(argv[2]);
    if(start<1 || stop<start || stop>28) return 1;
    for(int n=start;n<=stop;++n) Search(n).run(n);
}
