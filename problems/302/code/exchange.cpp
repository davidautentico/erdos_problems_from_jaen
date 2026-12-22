// Minimum-cover exchanges at singleton prime steps.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
constexpr int X=63000000;
struct Edge {int a,b,c;};
struct Event {int start,a,b,c;};
struct Link{int h,y,z,prev;};
vector<Link> links;
struct First{
    int height=X+1,second=X+1,head=-1;
    void hit(int h){
        if(h<height){
            second=height;height=h;
        }else second=min(second,h);
    }
};
vector<First> old(X+1);
vector<int> last(X+1),freq(X+1);
vector<unsigned char> used(X+1);
vector<vector<Edge>> seed(5004);
vector<int> primes{3,2},grid;

void remember(Edge t){
    auto offer=[&](int x,int y,int z){
        if(old[y].height>t.c && old[z].height>t.c){
            links.push_back({t.c,y,z,old[x].head});
            old[x].head=int(links.size())-1;
        }
    };
    offer(t.a,t.b,t.c);
    offer(t.b,t.a,t.c);
    offer(t.c,t.a,t.b);
    for(int w:{t.a,t.b,t.c})old[w].hit(t.c);
}

// Maintain a cover of the active residual edges; a selected vertex
// without private edges can be removed at no cost.
vector<int> head(X+1,-1),priv(X+1);
struct Node{int edge,prev;};
long long swaps=0,multiple=0;
void trim(vector<Event>& e,ofstream& out,bool rotate){
    vector<Node> nodes;
    for(auto t:e)if(t.start<=X)
        for(int w:{t.a,t.b,t.c})++freq[w];
    int cost=0;
    size_t i=0;
    vector<int> prices,queue;
    auto change=[&](int w,bool select){
        for(int k=head[w];k!=-1;k=nodes[k].prev){
            auto t=e[nodes[k].edge];
            int owner=0,count=0;
            for(int y:{t.a,t.b,t.c})if(y!=w && used[y]){owner=y;++count;}
            if(count==0){assert(select);++priv[w];}
            if(count==1){
                if(select){if(--priv[owner]==0)queue.push_back(owner);}
                else ++priv[owner];
            }
        }
        used[w]=select;
        cost+=select?1:-1;
    };
    for(int h:grid){
        while(i<e.size() && e[i].start<=h){
            auto t=e[i];
            int pick=t.a,count=0,owner=0;
            for(int w:{t.a,t.b,t.c}){
                nodes.push_back({int(i),head[w]});
                head[w]=int(nodes.size())-1;
                --freq[w];
                if(used[w]){++count;owner=w;}
            }
            if(count==1)++priv[owner];
            if(count==0){
                // Count prior private triples whose sole owner can be
                // released upon selecting w. Scores guide choices only.
                auto score=[&](int w){
                    int hits=0;
                    if(rotate){
                        int limit=32;
                        for(int k=nodes[head[w]].prev;k!=-1 && limit--;k=nodes[k].prev){
                            auto u=e[nodes[k].edge];
                            if(used[u.a]+used[u.b]+used[u.c]!=1)continue;
                            for(int x:{u.a,u.b,u.c})if(used[x] && priv[x]==1)++hits;
                        }
                    }
                    return make_pair(hits,freq[w]);
                };
                auto best=score(pick);
                for(int w:{t.b,t.c}){
                    auto cur=score(w);
                    if(cur>best){pick=w;best=cur;}
                }
                int before=cost;
                queue.clear();
                change(pick,true);
                for(int y:queue)if(!priv[y])change(y,false);
                swaps+=cost<=before;
                multiple+=cost<before;
            }
            ++i;
        }
        prices.push_back(cost);
    }
    for(int j=int(prices.size())-2;j>=0;--j)prices[j]=min(prices[j],prices[j+1]);
    out.write(reinterpret_cast<char*>(prices.data()),4*prices.size());
    for(auto t:e)for(int w:{t.a,t.b,t.c}){
        head[w]=-1;freq[w]=priv[w]=used[w]=0;
    }
}

int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=4 && argc!=5)return 1;
    bool rotate=argc==5 && string(argv[4])=="rotate";
    if(argc==5 && !rotate && string(argv[4])!="full")return 1;
    ofstream out(argv[1],ios::binary);
    ofstream trimmed(argv[2],ios::binary),control(argv[3],ios::binary);
    for(int p=2;p<=X;++p)if(!last[p])
        for(int i=p;i<=X;i+=p)last[i]=p;
    for(int p=5;p<=5003;++p)if(last[p]==p)primes.push_back(p);
    for(int h=1;h<=X;h+=max(1,min(1024,h/1024)))grid.push_back(h);
    for(int v=2;v*v<=X;++v)for(int u=1;u<v && v*(u+v)<=X;++u){
        int c=v*(u+v),p=max(last[u],last[c]);
        if(p<=5003 && gcd(u,v)==1)
            seed[p].push_back({u*v,u*(u+v),c});
    }
    for(auto t:seed[3])for(int i=1;i<=X/t.c;++i)
        if(last[i]<=3)remember({t.a*i,t.b*i,t.c*i});
    for(int p:primes)if(p>=5 && (argc==5 || p<773)){
        vector<Event> e;
        auto add=[&](Edge t){
            int x=0;
            for(int w:{t.a,t.b,t.c})if(w%p)x=w;
            int start=t.c;
            if(x && old[x].height<=t.c){
                for(int k=old[x].head;k!=-1;k=links[k].prev){
                    auto w=links[k];
                    if(w.h>t.c)continue;
                    int stop=min(old[w.y].second,old[w.z].second);
                    if(stop>start && (old[x].second<=t.c || (x<w.y && x<w.z)))start=stop;
                }
            }
            e.push_back({start,t.a,t.b,t.c});
            if(start<=X)for(int w:{t.a,t.b,t.c})++freq[w];
        };
        for(auto t:seed[p])for(int i=1;i<=X/t.c;++i)
            if(last[i]<=p)add({t.a*i,t.b*i,t.c*i});
        for(int q:primes){
            if(q==p)break;
            for(auto t:seed[q])if(t.c<=X/p)
                for(int i=1;i<=(X/p)/t.c;++i)if(last[i]<=p)
                    add({t.a*i*p,t.b*i*p,t.c*i*p});
        }
        sort(e.begin(),e.end(),[](Event a,Event b){
            if(a.start!=b.start)return a.start<b.start;
            if(a.c!=b.c)return a.c<b.c;
            return a.a<b.a;
        });
        int cost=0,delayed=0;
        size_t k=0;
        for(int h:grid){
            while(k<e.size() && e[k].start<=h){
                auto t=e[k++];
                for(int w:{t.a,t.b,t.c})--freq[w];
                if(used[t.a]||used[t.b]||used[t.c])continue;
                int pick=t.a;
                for(int w:{t.b,t.c})if(freq[w]>freq[pick])pick=w;
                used[pick]=1;++cost;
            }
            out.write(reinterpret_cast<char*>(&cost),4);
        }
        for(auto t:e){
            delayed+=t.start>t.c;
            remember({t.a,t.b,t.c});
            for(int w:{t.a,t.b,t.c}){used[w]=0;freq[w]=0;}
        }
        swaps=multiple=0;
        trim(e,trimmed,rotate);
        for(auto& t:e)t.start=t.c;
        sort(e.begin(),e.end(),[](Event a,Event b){return a.c!=b.c?a.c<b.c:a.a<b.a;});
        trim(e,control,rotate);
        if(rotate)cout<<swaps<<" "<<multiple<<" ";
        cout<<p<<" "<<e.size()<<" "<<delayed<<" "<<cost<<endl;
    }
    assert(out && trimmed && control);
}
