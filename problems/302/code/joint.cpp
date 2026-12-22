// Joint covers for aligned blocks of consecutive prime stages.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
constexpr int X=63000000;
struct Edge{int a,b,c;};
vector<int> ps{3,2},last(X+1),grid;
vector<vector<Edge>> seed(5004);
vector<unsigned> deg(X+1);
vector<unsigned char> used(X+1);
ofstream prices;
using List=vector<Edge>;
bool before(Edge x,Edge y){return x.c!=y.c?x.c<y.c:x.a<y.a;}
void cost(int l,int r,const List& e){
    int hdr[]={l,r};
    prices.write(reinterpret_cast<char*>(hdr),sizeof hdr);
    for(auto t:e)for(int x:{t.a,t.b,t.c})++deg[x];
    int total=0;size_t i=0;
    for(int h:grid){
        while(i<e.size() && e[i].c<=h){
            auto t=e[i++];
            for(int x:{t.a,t.b,t.c})--deg[x];
            if(used[t.a]||used[t.b]||used[t.c])continue;
            int y=t.a;
            for(int x:{t.b,t.c})if(deg[x]>deg[y])y=x;
            used[y]=1;
            ++total;
        }
        prices.write(reinterpret_cast<char*>(&total),4);
    }
    for(auto t:e)for(int x:{t.a,t.b,t.c}){deg[x]=0;used[x]=0;}
}
List block(int l,int r){
    List e;
    if(l==r){
        int p=ps[l];
        for(auto t:seed[p])for(int i=1;i<=X/t.c;++i)
            if(last[i]<=p)e.push_back({t.a*i,t.b*i,t.c*i});
        for(int j=0;j<l;++j)
            for(auto t:seed[ps[j]])if(t.c<=X/p)
                for(int i=1;i<=(X/p)/t.c;++i)if(last[i]<=p)
                    e.push_back({t.a*i*p,t.b*i*p,t.c*i*p});
        sort(e.begin(),e.end(),before);
    }else{
        int m=(l+r)/2;
        auto a=block(l,m),b=block(m+1,r);
        e.resize(a.size()+b.size());
        merge(a.begin(),a.end(),b.begin(),b.end(),e.begin(),before);
    }
    cost(l,r,e);
    return e;
}
int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=2)return 1;
    prices.open(argv[1],ios::binary);
    for(int p=2;p<=X;++p)if(!last[p])
        for(int i=p;i<=X;i+=p)last[i]=p;
    for(int p=5;p<=5003;++p)if(last[p]==p)ps.push_back(p);
    for(int h=1;h<=X;h+=max(1,min(1024,h/1024)))grid.push_back(h);
    for(int v=2;v*v<=X;++v)for(int u=1;u<v && v*(u+v)<=X;++u){
        int c=v*(u+v),p=max(last[u],last[c]);
        if(p<=5003 && gcd(u,v)==1)
            seed[p].push_back({u*v,u*(u+v),c});
    }
    size_t count=0;
    for(int l=2;l<int(ps.size());){
        int len=l<66?8:l<162?16:64;
        int r=min(int(ps.size())-1,l+len-1);
        auto e=block(l,r);
        cout<<ps[l]<<" "<<ps[r]<<" "<<e.size()<<endl;
        count+=e.size();
        l=r+1;
    }
    prices.close();
    assert(count==174752680 && prices);
}
