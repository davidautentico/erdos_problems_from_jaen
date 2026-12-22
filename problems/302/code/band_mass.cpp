// Integrate the extra rank in the split from {2,3} to each prefix.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
constexpr int X=63000000;
#include "band_rank.hpp"
using Wide=__int128;
constexpr Wide G=Wide(1000000000000LL)*1000000000000LL;
void show(Wide x){if(x>=10)show(x/10);cout<<int(x%10);}
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=2)return 1;
    BandRank b;b.load(argv[1]);
    for(int q=5;q<727;++q){
        bool prime=true;
        for(int p=2;p*p<=q;++p)if(q%p==0)prime=false;
        if(!prime)continue;
        int m=0,count=0,peak=0,total=0;
        Wide mass=0;
        for(auto e:b.events){
            int k=abs(e.id)-1;
            if(b.rows[k].stage>q)continue;
            int d=b.change(k,e.id>0?1:-1);
            if(d){
                mass+=d>0?G/e.h:-((G+e.h-1)/e.h);
                ++count;
            }
            m+=d;
            if(e.id>0)++total;
            peak=max(peak,m);
        }
        assert(m==0 && mass>=0);
        cout<<q<<" "<<count<<" ";show(mass);
        cout<<" "<<total<<" "<<peak<<"\n";
    }
    cerr<<"largest component "<<b.largest<<endl;
}
