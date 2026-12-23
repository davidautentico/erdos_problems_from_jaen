// List crossings isolated after splitting into largest-prime classes.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
constexpr int X=63000000;
struct Triple{int a,b,c;};
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif

    bool full=argc==3 && string(argv[2])=="--carry";
    if(argc>2 && !full)return 1;
    int limit=full?5004:727;
    vector<int> rank(1782);
    bool pairs=argc==2 && string(argv[1])=="--pairs";
    if(argc>=2 && !pairs){
        ifstream file(argv[1]);
        for(int i=1;i<=1781;++i){
            int h,f;file>>h>>f;assert(file && h==i);
            rank[i]=i-f;
        }
    }
    vector<int> last(X+1);
    vector<vector<Triple>> seed(5004);
    for(int p=2;p<=X;++p)if(!last[p])
        for(int i=p;i<=X;i+=p)last[i]=p;
    for(int v=2;v*v<=X;++v)for(int u=1;u<v && v*(u+v)<=X;++u){
        int c=v*(u+v),p=max(last[u],last[c]);
        if(p<limit && gcd(u,v)==1)
            seed[p].push_back({u*v,u*(u+v),c});
    }
    vector<int> primes{3,2};
    for(int p=5;p<limit;++p)if(last[p]==p)primes.push_back(p);
    vector<int> first(X+1,X+1),common(X+1,X+1);

    // Second pass records all changes of the birth height for
    // old endpoints occurring in at least one candidate.
    vector<int> watched(X+1);
    struct Query{int p,h,r,x,y,z;};
    vector<Query> queries;
    vector<vector<pair<int,int>>> history(1);
    for(int pass=0;pass<2;++pass){
        fill(first.begin(),first.end(),X+1);
        fill(common.begin(),common.end(),X+1);
        auto record=[&](int w,int p,int h){
            if(h>=first[w])return;
            first[w]=h;
            if(pass && watched[w])history[watched[w]].emplace_back(p,h);
        };
        for(int p:primes){
            vector<Triple> edges;
            if(p>=5){
                // Primitive p and arbitrary p-smooth scale.
                for(auto t:seed[p])for(int i=1;i<=X/t.c;++i)
                    if(last[i]<=p)edges.push_back({t.a*i,t.b*i,t.c*i});
                // Smaller primitive prime and a scale divisible by p.
                for(int q:primes){
                    if(q==p)break;
                    for(auto t:seed[q])if(t.c<=X/p)
                        for(int i=1;i<=(X/p)/t.c;++i)if(last[i]<=p)
                            edges.push_back({t.a*i*p,t.b*i*p,t.c*i*p});
                }
            }
            if(p==2){
                for(auto t:seed[3])for(int i=1;i<=X/t.c;++i)if(last[i]<=3)
                    for(int x:{t.a,t.b,t.c}){common[x*i]=min(common[x*i],t.c*i);record(x*i,2,t.c*i);}
            }
            sort(edges.begin(),edges.end(),[](Triple x, Triple y){
                return x.c!=y.c?x.c<y.c:x.a<y.a;
            });
            for(auto t:edges)if(t.a%p==0 && t.b%p==0 && t.c%p==0)
                for(int x:{t.a,t.b,t.c})common[x]=min(common[x],t.c);

            // Below the first possible crossing above p, compute exact
            // ranks by removing disjoint larger-prime copies.
            if(!pass && argc>=2 && !pairs && p>=5){
                int H=min(1781,p*(p+1)/2-1);
                vector<int> exact(rank.begin(),rank.begin()+H+1),next(H+2,H+1);
                for(int q=p+1;q<=H;++q)if(last[q]==q)
                    for(int m=q;m<=H;++m)exact[m]-=rank[m/q];
                for(int m=H;m>=1;--m){
                    int jump=exact[m]-exact[m-1];
                    assert(jump==0||jump==1);
                    next[m]=jump?m:next[m+1];
                }
                for(int m=1;m<=H;++m){
                    int& b=common[p*m];
                    if(b<=H*p)b=p*next[b/p];
                }
            }
            for(auto t:edges){
                int x=0,y=0,z=0;
                for(int w:{t.a,t.b,t.c})if(w%p)x=w;else if(!y)y=w;else z=w;
                if(!pass && pairs && x && min(common[y],common[z])>t.c)
                    cout<<p<<" "<<t.c<<" "<<first[x]<<" "<<x<<" "<<y<<" "<<z<<" "<<common[y]<<" "<<common[z]<<"\n";
                if(!pass && x && min({common[x],common[y],common[z]})>t.c){
                    if(!watched[x]){watched[x]=history.size();history.emplace_back();}
                    queries.push_back({p,t.c,min({common[x],common[y],common[z]}),x,y,z});
                }
            }
            for(auto t:edges)for(int w:{t.a,t.b,t.c})record(w,p,t.c);
        }
        if(pairs)return 0;
    }
    assert(queries.size()==(full?251370:argc==1?20429:20736));
    for(auto t:queries){
        // At earlier cut i only the nonmultiple can be in the residual base.
        int h=t.h;
        auto& hist=history[watched[t.x]];
        int bound=t.p;
        for(auto it=hist.rbegin();it!=hist.rend();++it){
            auto [q,b]=*it;
            if(q==2||q>=t.p)continue;
            int r=min(t.r,b);
            if(h<r)cout<<bound<<" "<<t.p<<" "<<h<<" "<<r<<" "<<t.x<<" "<<t.y<<" "<<t.z<<"\n";
            h=max(h,r);bound=q;
        }
        if(h<t.r)cout<<bound<<" "<<t.p<<" "<<h<<" "<<t.r<<" "<<t.x<<" "<<t.y<<" "<<t.z<<"\n";
    }
}
