// Cost of adding one prime, counted by a cover of newly exposed edges.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
constexpr int X=63000000;
struct Triple{int a,b,c;};
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=3)return 1;
    ofstream out(argv[1],ios::binary);
    vector<int> last(X+1);
    vector<vector<Triple>> seed(5004);
    for(int p=2;p<=X;++p)if(!last[p])
        for(int i=p;i<=X;i+=p)last[i]=p;
    for(int v=2;v*v<=X;++v)for(int u=1;u<v && v*(u+v)<=X;++u){
        int c=v*(u+v),p=max(last[u],last[c]);
        if(p<=5003 && gcd(u,v)==1)
            seed[p].push_back({u*v,u*(u+v),c});
    }
    vector<int> primes{3,2};
    for(int p=5;p<=5003;++p)if(last[p]==p)primes.push_back(p);
    vector<int> first(X+1,X+1),busy(X+1);
    ofstream intervals(argv[2]);
    set<int> vertices;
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
                for(int x:{t.a,t.b,t.c})first[x*i]=min(first[x*i],t.c*i);
        }
        sort(edges.begin(),edges.end(),[](Triple x, Triple y){
            return x.c!=y.c?x.c<y.c:x.a<y.a;
        });
        for(auto t:edges)if(t.a%p==0 && t.b%p==0 && t.c%p==0)
            for(int x:{t.a,t.b,t.c})first[x]=min(first[x],t.c);
        vector<int> events;
        int eligible=0,delays=0;
        for(auto t:edges){
            int end=min({first[t.a],first[t.b],first[t.c]});
            if(end<=t.c)continue;
            int start=max({t.c,busy[t.a],busy[t.b],busy[t.c]});
            ++eligible;
            for(int x:{t.a,t.b,t.c})assert(vertices.insert(x).second);
            delays+=start>t.c;
            if(start<end){
                events.push_back(start);events.push_back(-end);
                busy[t.a]=busy[t.b]=busy[t.c]=end;
            }
        }
        for(auto t:edges)for(int x:{t.a,t.b,t.c}){
            first[x]=min(first[x],t.c);
            busy[x]=0;
        }
        sort(events.begin(),events.end());
        intervals<<p<<" "<<events.size();
        for(int x:events)intervals<<" "<<x;
        intervals<<endl;
        vector<unsigned char> used(X/p+1);
        int cost=0;
        size_t pos=0;
        for(int h=1;h<=X;h+=max(1,min(1024,h/1024))){
            while(pos<edges.size() && edges[pos].c<=h){
                auto t=edges[pos++];
                int first=0;
                for(int x:{t.a,t.b,t.c})if(x%p==0){
                    if(used[x/p]){first=0;break;}
                    if(!first)first=x/p;
                }
                if(first){used[first]=1;++cost;}
            }
            out.write(reinterpret_cast<char*>(&cost),4);
        }
        cout<<p<<" "<<edges.size()<<" "<<cost<<" "<<eligible<<" "<<delays<<endl;
    }
    assert(out && intervals && vertices.size()==20433);
}
