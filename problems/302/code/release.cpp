// Static covers at low heights, with a matching of old triples
// whose incident edges have all been covered by the new selection.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <fstream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
constexpr int H=50000;
struct Edge{int a,b,c;};
vector<Edge> layer[H+1],old[H+1];
vector<int> incident[H+1];
int factor[H+1],degree_[H+1],mark[H+1],known[H+1],stamp;
bool selected[H+1],safe_[H+1];
bool safe(int v,int h){
    if(selected[v])return true;
    if(known[v]==stamp)return safe_[v];
    known[v]=stamp;
    for(auto t:old[v]){
        if(t.c>h)break;
        if(!selected[t.a] && !selected[t.b] && !selected[t.c])
            return safe_[v]=false;
    }
    return safe_[v]=true;
}

int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc>2)return 1;
    ofstream witness;
    if(argc==2)witness.open(argv[1],ios::binary);
    for(int p=2;p<=H;++p)if(!factor[p])
        for(int i=p;i<=H;i+=p)factor[i]=p;
    for(int v=2;v*v<=H;++v)for(int u=1;u<v && v*(u+v)<=H;++u)
        if(gcd(u,v)==1)for(int d=1;d<=H/(v*(u+v));++d){
            int c=d*v*(u+v),p=max(factor[c],factor[u]);
            if(p<=317)layer[p].push_back({d*u*v,d*u*(u+v),c});
        }
    for(int p=3;p<=317;++p)if(factor[p]==p){
        auto& edges=layer[p];
        auto less=[](Edge s,Edge t){return s.c!=t.c?s.c<t.c:s.a<t.a;};
        sort(edges.begin(),edges.end(),less);
        vector<int> choice,touched;
        int n=0,previous=-1;
        for(int h=1;p>=5 && h<=H;h+=max(1,h/1024)){
            if(h<p*(p+1)/2)continue;
            while(n<int(edges.size()) && edges[n].c<=h){
                auto t=edges[n];
                for(int v:{t.a,t.b,t.c}){
                    if(incident[v].empty())touched.push_back(v);
                    incident[v].push_back(n);
                }
                ++n;
            }
            if(n!=previous){
                previous=n;
                for(int v:choice)selected[v]=false;
                choice.clear();
                set<pair<int,int>> heap;
                for(int v:touched){
                    degree_[v]=incident[v].size();
                    heap.emplace(-degree_[v],v);
                }
                vector<int> hits(n);
                while(!heap.empty()){
                    int x=heap.begin()->second;
                    choice.push_back(x);
                    for(int i:incident[x])if(++hits[i]==1){
                        auto t=edges[i];
                        for(int v:{t.a,t.b,t.c}){
                            auto erased=heap.erase({-degree_[v],v});
                            assert(erased==1);
                            if(--degree_[v])heap.emplace(-degree_[v],v);
                        }
                    }
                }
                for(int v:choice){
                    for(int i:incident[v])if(hits[i]==1){selected[v]=true;break;}
                    if(!selected[v])for(int i:incident[v])--hits[i];
                }
                choice.erase(remove_if(choice.begin(),choice.end(),
                    [](int v){return !selected[v];}),choice.end());
                for(int k:hits)assert(k>0);
            }
            ++stamp;
            int credit=0,multi=0;
            vector<int> packed;
            for(int x:choice)if(x%p && mark[x]!=stamp){
                for(auto t:old[x]){
                    if(t.c>h)break;
                    if(mark[t.a]==stamp||mark[t.b]==stamp||mark[t.c]==stamp)continue;
                    if(safe(t.a,h)&&safe(t.b,h)&&safe(t.c,h)){
                        mark[t.a]=mark[t.b]=mark[t.c]=stamp;
                        ++credit;
                        packed.insert(packed.end(),{x,t.a,t.b,t.c});
                        multi+=incident[x].size()>1;
                        break;
                    }
                }
            }
            assert(credit<=int(choice.size()));
            if(argc==2){
                witness.write(reinterpret_cast<const char*>(choice.data()),4*choice.size());
                if(credit)witness.write(reinterpret_cast<const char*>(packed.data()),4*packed.size());
                assert(witness);
            }
            cout<<p<<" "<<h<<" "<<choice.size()<<" "<<credit<<" "<<multi<<"\n";
        }
        for(int v:choice)selected[v]=false;
        for(int v:touched)incident[v].clear();
        for(auto t:edges)for(int v:{t.a,t.b,t.c})old[v].push_back(t);
        for(int v=1;v<=H;++v)sort(old[v].begin(),old[v].end(),less);
    }
}
