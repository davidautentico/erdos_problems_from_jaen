// Exact simultaneous insertion counts for triples, with positions 0,...,n-1.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>

using Mask = std::uint64_t;
using Histogram = std::array<Mask,64>;
static int index_of(Mask x) { return __builtin_ctzll(x); }
static int size(Mask x) { return __builtin_popcountll(x); }
static Mask first(Mask x) { return x & -x; }

struct Search {
    Mask link[64][64]{}, common[64]{}, conflicts[64]{};
    Mask all, maximum=0;
    Histogram full{}, cube{};

    explicit Search(int n) : all((Mask(1)<<n)-1) {
        for(int i=0;i<n;++i) for(int j=0;j<n;++j) if(i!=j) {
            for(int z : {2*i-j, 2*j-i, (i+j)%2 ? -1 : (i+j)/2})
                if(0<=z && z<n) link[i][j] |= Mask(1)<<z;
        }
    }

    // chosen has no triple. Each new site must avoid completing a pair
    // of chosen sites or a pair with one chosen and one original site.
    int pack(Mask options, Mask chosen, int value, int best) const {
        best=std::max(best,value);
        while(value+size(options)>best) {
            Mask bit=first(options);
            int i=index_of(bit);
            options ^= bit;
            Mask next=options & ~conflicts[i];
            for(Mask t=chosen;t;t&=t-1) next &= ~link[i][index_of(t)];
            best=pack(next,chosen|bit,value+1,best);
        }
        return best;
    }

    int statistic(Mask x) {
        Mask options=0;
        for(Mask t=all^x;t;t&=t-1) {
            int i=index_of(t);
            conflicts[i]=0;
            common[i]=x;
            bool blocked=false;
            for(Mask y=x;y;y&=y-1) {
                Mask m=link[i][index_of(y)];
                conflicts[i] |= m;
                Mask witnesses=m & y & (y-1);
                if(witnesses) {
                    blocked=true;
                    // Every witnessed pair contains the least bit of y.
                    common[i] &= first(y) | (size(witnesses)==1 ? witnesses : 0);
                    if(!common[i]) break;
                }
            }
            if(blocked && common[i]) options |= first(t);
        }
        return pack(options,0,0,0);
    }

    void visit(Mask x, Mask options) {
        ++full[statistic(x)];
        if(size(x)>size(maximum)) maximum=x;
        while(options) {
            Mask bit=first(options);
            options ^= bit;
            Mask next=options;
            for(Mask t=x;t;t&=t-1) next &= ~link[index_of(bit)][index_of(t)];
            visit(x|bit,next);
        }
    }

    void run(int n) {
        visit(0,all);
        for(Mask x=maximum;x;x=(x-1)&maximum) ++cube[statistic(x)];
        ++cube[statistic(0)];
        std::cout << n << ' ' << maximum;
        for(int j=0;j<=size(maximum);++j) std::cout << ' ' << full[j] << ' ' << cube[j];
        std::cout << std::endl;
    }
};

int main(int argc, char **argv) {
    if(argc!=3) return 1;
    int start=std::stoi(argv[1]), stop=std::stoi(argv[2]);
    if(start<1 || start>stop || stop>63) return 1;
    for(int n=start;n<=stop;++n) Search(n).run(n);
}
