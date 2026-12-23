// Reverse records come in descending prime order, with increasing
// heights at each prime. Integrate their prefix maximum in both orders.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Z=__int128;
const Z G=Z(1000000000000LL)*1000000000000LL;
void show(Z x){if(x>=10)show(x/10);cout<<int(x%10);}
struct Point {int h,all,terminal;};
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=3)return 1;
    ifstream samples(argv[1],ios::binary),projected(argv[2]);
    vector<vector<Point>> points(5004);
    int p,h,a,b;
    while(projected>>p>>h>>a>>b){
        assert(2<=p && p<5003 && h>0 && a<=h && a>=b);
        auto& v=points[p];
        assert(v.empty()||h>v.back().h);
        v.push_back({h,a,b});
    }
    assert(projected.eof());
    vector<int> ps{3,2},grid;
    for(int q=5;q<=5003;++q){
        bool prime=true;
        for(int d=2;d*d<=q;++d)if(q%d==0)prime=false;
        if(prime)ps.push_back(q);
    }
    for(int i=1;i<=63000000;i+=max(1,min(1024,i/1024)))grid.push_back(i);
    vector<int> old(grid.size()),best[2];
    for(auto &v:best)v.resize(grid.size());
    size_t read=0;
    for(int q:ps){
        samples.read(reinterpret_cast<char*>(old.data()),4*grid.size());
        assert(samples);
        cout<<q;
        auto& v=points[q];
        read+=v.size();
        for(int j:{0,1}){
            size_t k=0;
            int count=0,peak=0,first=0;
            long long sum=0;
            Z mass=0;
            int top=0;
            for(size_t i=0;i<grid.size();++i){
                if(k<v.size() && v[k].h==grid[i]){
                    int d=(j?v[k].terminal:v[k].all)-old[i];
                    assert(j?d>=0:d>0);
                    if(d){
                        ++count;
                        if(!first)first=grid[i];
                        peak=max(peak,d);sum+=d;
                        best[j][i]=max(best[j][i],d);
                    }
                    ++k;
                }
                if(best[j][i]>top){
                    mass+=(G*(best[j][i]-top)+grid[i]-1)/grid[i];
                    top=best[j][i];
                }
            }
            assert(k==v.size());
            cout<<" "<<count<<" "<<first<<" "<<peak<<" "<<sum<<" ";show(mass);
        }
        cout<<"\n";
    }
    for(auto &v:points){assert(v.size()<=read);read-=v.size();}
    assert(!read && samples.peek()==EOF);
}
