// Direct extra cover density forced between 719 and 5003.
// At a fixed base, an arriving edge raises the active rank by
// zero or one. Integrate the rectangles on which it raises it.
#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;
constexpr int X=63000000;
#include "band_rank.hpp"
#include "carry.hpp"
using Z=__int128;
const Z G=Z(1000000000000LL)*1000000000000LL;
void show(Z x){if(x>=10)show(x/10);cout<<int(x%10);}
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=2)return 1;
    Carry c;
    c.init(argv[1]);
    int base=c.idx[719];
    for(int p:c.primes)if(p>719){
        int count=0;
        Z total=0;
        for(auto u:c.updates[p])if(u.l<=base && base<u.r){
            total+=u.d>0?G/u.h:-((G+u.h-1)/u.h);
            ++count;
        }
        assert(total>=0);
        cout<<p<<" "<<count<<" ";show(total);cout<<"\n";
    }
}
