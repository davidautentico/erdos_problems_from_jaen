// Upper envelope for all nondecreasing choices of transfer heights.
// Input sorted crossing intervals, output prefix integrals rounded up.
#include <iostream>
#include <algorithm>
#include <vector>
#include <cassert>
using namespace std;
using Z=__int128;
const Z G=Z(1000000000000LL)*1000000000000LL;
void show(Z x){if(x>=10)show(x/10);cout<<int(x%10);}
struct Edge{int a,p,l,r,x,y,z;};
int main(){
#ifdef NDEBUG
    return 2;
#endif
    vector<Edge> e;
    Edge t;
    vector<int> h;
    while(cin>>t.a>>t.p>>t.l>>t.r>>t.x>>t.y>>t.z)if(t.p>719){
        assert(t.p<=5003 && t.l>0 && t.l<t.r && (e.empty() || e.back().p<=t.p));
        e.push_back(t);
        h.push_back(t.l);
    }
    assert(cin.eof() && e.size()==231670);
    sort(h.begin(),h.end());
    h.erase(unique(h.begin(),h.end()),h.end());
    vector<int> v(h.size()+1),d(h.size()+1);
    size_t s=0;
    for(int p=727;p<=5003;++p){
        if(s==e.size()||e[s].p!=p)continue;
        fill(d.begin(),d.end(),0);
        for(;s<e.size()&&e[s].p==p;s++){
            auto row=e[s];
            ++d[lower_bound(h.begin(),h.end(),row.l)-h.begin()];
            --d[lower_bound(h.begin(),h.end(),row.r)-h.begin()];
        }
        int count=0;
        Z z=0;
        for(size_t i=0;i<h.size();++i){
            count+=d[i];
            v[i+1]=max(v[i],v[i+1]+count);
            if(v[i+1]>v[i])z+=(G*(v[i+1]-v[i])+h[i]-1)/h[i];
        }
        cout<<p<<" "<<v.back()<<" ";show(z);cout<<"\n";
    }
    cerr<<"births "<<h.size()<<" first "<<h.front()<<endl;
}
