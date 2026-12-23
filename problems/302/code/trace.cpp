// Reconstruct the propagated ranks from constant runs of split excess.
// Only the small prefix needed for future children and the projection
// grid are stored. No ranks are interpolated between samples.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Z=__int128;
const Z G=Z(1000000000000LL)*1000000000000LL;
constexpr int X=63000000;
Z weight(int v,int a,int b){
    Z x=G*v,y=Z(a)*b;
    return x/y*(b-a)+(x%y)*(b-a)/y;
}
void show(Z x){if(x>=10)show(x/10);cout<<int(x%10);}
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=3)return 1;
    ifstream f(argv[1],ios::binary);
    ofstream samples(argv[2],ios::binary);
    vector<int> ps{3,2},grid;
    for(int p=5;p<=5003;++p){
        bool prime=true;
        for(int d=2;d*d<=p;++d)if(p%d==0)prime=false;
        if(prime)ps.push_back(p);
    }
    for(int h=1;h<=X;h+=max(1,min(1024,h/1024)))grid.push_back(h);
    vector<int> rank(X/2+1),v(grid.size());
    auto get=[&](){
        int k;
        f.read(reinterpret_cast<char*>(&k),4);
        assert(f);
        return k;
    };
    for(int p:ps){
        int l=1,d=0;
        Z total=0;
        size_t a=0;
        for(;;){
            int r=get();
            if(!r)r=X+1;
            assert(l<=r && r<=X+1);
            if(d)total+=weight(d,l,r);
            for(int i=l,end=min(r,X/p+1);i<end;++i)
                rank[i]+=rank[i/p]+d;
            while(a<grid.size() && grid[a]<r){
                int h=grid[a];
                v[a]+=rank[h/p]+d;
                assert(v[a]<=h && (!a || v[a]>=v[a-1]));
                if(h<=X/p)assert(rank[h]==v[a]);
                ++a;
            }
            if(r==X+1)break;
            l=r;
            d=get();
            assert(d>=0 && d<=l);
        }
        // The first stage has no edges, including through X/2.
        if(p==3)assert(!total);
        samples.write(reinterpret_cast<const char*>(v.data()),4*v.size());
        cout<<p<<" ";show(total);cout<<endl;
    }
    assert(samples && f.peek()==EOF);
}
