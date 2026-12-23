// Independent audit of every cover update using static components
// and direct enumeration of their height, base and stage cells.
#include <map>
#include <vector>
#include <fstream>
#include <iostream>
#include <algorithm>
#include <set>
#include <tuple>
#include <functional>
#include <cassert>
using namespace std;
constexpr int X=63000000;
#include "band_rank.hpp"
#include "carry.hpp"
using U=unsigned long long;
struct E{int cut,p,l,r,x,y,z;};
map<tuple<int,int,int>,int> check;
void inject(int q,int h,int a,int b,int d){
    check[{q,h,a}]+=d;
    check[{q,h,b}]-=d;
}
map<int,int> rt;
int root(int x){
    if(!rt.count(x))return rt[x]=x;
    return rt[x]==x?x:rt[x]=root(rt[x]);
}
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=2)return 1;
    ifstream in(argv[1]);
    vector<E> arr;
    E e;
    while(in>>e.cut>>e.p>>e.l>>e.r>>e.x>>e.y>>e.z){
        arr.push_back(e);
        int u=root(e.x),v=root(e.y),w=root(e.z);
        rt[u]=rt[v]=w;
    }
    assert(in.eof());
    map<int,vector<E>> blocks;
    for(auto a:arr)blocks[root(a.x)].push_back(a);
    Carry c;
    c.init(argv[1]);
    for(int q:c.primes)for(auto u:c.updates[q])inject(q,u.h,u.l,u.r,u.d);
    long long tests=0;
    for(auto&entry:blocks){
        auto& b=entry.second;
        assert(b.size()<64);
        map<int,U> stars;
        set<int> times,cuts;
        for(size_t i=0;i<b.size();i++){
            auto a=b[i];
            for(int x:{a.x,a.y,a.z})stars[x]|=1ULL<<i;
            times.insert(a.l);
            times.insert(a.r);
            cuts.insert(c.idx[a.cut]);
        }
        map<U,int> memo{{0,0}};
        function<int(U)> solve=[&](U mask)->int{
            if(memo.count(mask))return memo[mask];
            int mx=0;
            U w=0;
            for(auto a:stars)if(__builtin_popcountll(mask&a.second)>mx){
                mx=__builtin_popcountll(mask&a.second);
                w=mask&a.second;
            }
            if(mx==1)return memo[mask]=__builtin_popcountll(mask);
            int best=1+solve(mask^w);
            int target=__builtin_ctzll(w);
            for(auto a:stars)if((a.second>>target)&1ULL)
                best=min(best,1+solve(mask&~a.second));
            return memo[mask]=best;
        };
        int p=0;
        for(int q:cuts){
            for(auto it=times.begin();next(it)!=times.end();++it){
                int t=*it,cost=0;
                U mask=0;
                for(size_t i=0;i<b.size();i++){
                    auto a=b[i];
                    tests++;
                    if(c.idx[a.cut]>=q && a.l<=t && t<a.r){
                        mask|=1ULL<<i;
                        int k=solve(mask);
                        if(k>cost){
                            inject(a.p,t,p,q,-1);
                            inject(a.p,*next(it),p,q,1);
                            cost=k;
                        }
                    }
                }
            }
            p=q;
        }
    }
    for(auto a:check)assert(a.second==0);
    cout<<blocks.size()<<" components, "<<tests<<" visits, "<<check.size()<<" keys all ok\n";
}
