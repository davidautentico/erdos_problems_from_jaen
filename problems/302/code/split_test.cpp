// Alternate enumeration by (y-x)(z-x)=x^2 on a smaller range.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
#include <array>
using namespace std;
using Row=array<int,3>;
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=3)return 1;
    const int H=2000000;
    vector<int> factor(H+1),first(H+1,H+1);
    vector<vector<Row>> rows(5004);
    for(int p=2;p<=H;++p)if(!factor[p])
        for(int i=p;i<=H;i+=p)factor[i]=p;
    vector<long long> ds;
    int total=0,eligible=0;
    for(int x=2;x<H/2;++x)if(factor[x]<=5003){
        ds.assign(1,1);
        for(int n=x;n>1;){
            int p=factor[n],e=0;
            while(n%p==0){++e;n/=p;}
            int len=ds.size();
            long long mul=1;
            for(int j=1;j<=2*e;++j){
                mul*=p;
                for(int k=0;k<len;++k)if(ds[k]*mul<x)ds.push_back(ds[k]*mul);
            }
        }
        for(auto d:ds){
            long long z=x+1LL*x*x/d;
            if(z>H)continue;
            int y=x+d;
            int p=max({factor[x],factor[y],factor[z]});
            if(p<=5003){rows[p].push_back({int(z),x,y});++total;}
        }
    }
    ifstream in(argv[1],ios::binary),events(argv[2]);
    for(int j=0;j<670;++j){
        int p,n;events>>p>>n;
        vector<int> ends;
        for(int i=0;i<n;++i){int t;events>>t;if(abs(t)<=H)ends.push_back(t);}
        auto& edges=rows[p];
        sort(edges.begin(),edges.end());
        for(auto [z,x,y]:edges)if(p==3 || (z%p==0 && x%p==0 && y%p==0))
            for(int a:{x,y,z})first[a]=min(first[a],z);
        vector<int> rec;
        if(p>=5)for(auto [z,x,y]:edges){
            int e=min({first[x],first[y],first[z]});
            if(z<e){
                rec.push_back(z);++eligible;
                if(e<=H)rec.push_back(-e);
            }
        }
        sort(rec.begin(),rec.end());
        assert(ends==rec);
        vector<bool> chosen(H+1);
        size_t k=0;
        int cost=0;
        for(int h=1;h<=63000000;h+=max(1,min(1024,h/1024))){
            int given;in.read(reinterpret_cast<char*>(&given),4);
            if(h>H || p<5)continue;
            while(k<edges.size() && edges[k][0]<=h){
                auto [z,x,y]=edges[k++];
                if(!chosen[x]&&!chosen[y]&&!chosen[z]){
                    chosen[x%p?y:x]=true;
                    ++cost;
                }
            }
            assert(cost==given);
        }
        for(auto [z,x,y]:edges)for(int a:{x,y,z})first[a]=min(first[a],z);
    }
    assert(events && in);
    cout<<total<<" triples, "<<eligible<<" eligible through "<<H<<endl;
}
