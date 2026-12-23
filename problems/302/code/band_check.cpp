// Verify rows individually by incident edges, independently of prime-pair
// enumeration. Truncate each interval before any unverified contact.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
#include "incidence.hpp"

int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc>2)return 1;
    for(int p=2;p<=X;++p)if(!factor[p])
        for(int i=p;i<=X;i+=p)factor[i]=p;
    vector<int> rank(1782);
    int bound=0;
    if(argc==2){
        ifstream file(argv[1]);
        int h,f;
        while(file>>h>>f){
            ++bound;
            assert(h==bound && h<=1781);
            rank[h]=h-f;
        }
        assert(file.eof() && (bound==64 || bound==1781));
    }
    auto value=[&](int p,int h){
        assert(h<=1781 && h<p*(p+1)/2);
        int k=rank[h];
        for(int i=p+1;i<=h;++i)if(factor[i]==i)k-=rank[h/i];
        return k;
    };
    int q,p,l,r,x,y,z,n=0,contacts=0;
    while(cin>>q>>p>>l>>r>>x>>y>>z){
        assert(5<=q && q<=p && p<=5003 && factor[p]==p && factor[q]==q);
        assert(x>0 && y>0 && z>y && max(x,z)<=l && l<r && r<=X+1);
        assert(factor[x]<p && factor[y]==p && factor[z]==p);
        int a=min(x,y),c=max(x,z),b=x+y+z-a-c;
        assert(a<b && b<c && 1LL*a*(b+c)==1LL*b*c);
        assert(incident(x,q,r-1).empty());
        int limit=r;
        for(int v:{x,y,z}){
            int t=factor[v];
            if(t<5)continue;
            int h=(r-1)/t;
            auto list=incident(v/t,t+1,h);
            if(list.empty())continue;
            ++contacts;

            int k=list[0][2];
            if(h>bound)limit=min(limit,t*k);
            else assert(value(t,k-1)==value(t,h));
        }

        if(l<limit)cout<<q<<" "<<p<<" "<<l<<" "<<limit<<" "<<x<<" "<<y<<" "<<z<<"\n";
        ++n;
    }
    assert(cin.eof());
    cerr<<n<<" rows, "<<contacts<<" child contacts"<<endl;
}
