// Optional search for low-mass sets not covered by a vertex pair.
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
#include <set>
using namespace std;
using Edge=array<int,3>;
constexpr int H=8191;
double x[H+1];
vector<Edge> edges;
vector<int> inc[H+1];
bool on[H+1];
set<vector<int>> cuts;
int seen[20000],tick;

void expand(vector<int>& D, double room,int depth){
    if(cuts.size()>3000)return;
    vector<int> inner,border;
    int now=++tick;
    for(int u:D)for(int i:inc[u])if(seen[i]!=now){
        seen[i]=now;
        auto t=edges[i];
        double cost=0;
        int n=0;
        for(int v:t)if(!on[v]){cost+=x[v];++n;}
        if(!n)inner.push_back(i);
        else if(depth && cost<room)border.push_back(i);
    }
    if(inner.empty())return;
    vector<pair<int,int>> pairs;
    for(int a:edges[inner[0]]){
        int j=-1;
        for(int i:inner){
            auto e=edges[i];
            if(e[0]!=a&&e[1]!=a&&e[2]!=a){j=i;break;}
        }
        if(j<0)return;
        for(int b:edges[j]){
            bool ok=true;
            for(int i:inner){
                auto e=edges[i];
                if(e[0]!=a&&e[1]!=a&&e[2]!=a&&e[0]!=b&&e[1]!=b&&e[2]!=b){ok=false;break;}
            }
            if(ok)pairs.emplace_back(a,b);
        }
    }
    if(pairs.empty()){
        auto V=D;sort(V.begin(),V.end());cuts.insert(V);return;
    }
    if(!depth)return;
    auto [a,b]=pairs[0];
    for(int j:border){
        auto t=edges[j];
        if(find(t.begin(),t.end(),a)!=t.end()||find(t.begin(),t.end(),b)!=t.end())continue;
        int n=D.size();double r=room;
        for(int v:t)if(!on[v]){on[v]=true;D.push_back(v);r-=x[v];}
        expand(D,r,depth-1);
        while(int(D.size())>n){on[D.back()]=false;D.pop_back();}
    }
}
int main(int argc,char**argv){
    int h=argc==3?stoi(argv[2]):5922;
    if(h<1||h>H)return 1;
    for(int i=1;i<=h;++i)cin>>x[i];
    int n;cin>>n;
    for(int i=0;i<n;++i){
        Edge e;for(int &v:e)cin>>v;
        if(max({x[e[0]],x[e[1]],x[e[2]]})>=.999999)continue;
        for(int v:e)inc[v].push_back(edges.size());
        edges.push_back(e);
    }
    while(cin>>n){
        vector<int>D(n);double room=2.999999;
        for(int& v:D){cin>>v;on[v]=true;room-=x[v];}
        if(room>0)expand(D,room,stoi(argv[1]));
        for(int v:D)on[v]=false;
    }
    for(auto& D:cuts){for(int v:D)cout<<v<<" ";cout<<endl;}
}
