// Optional search for upper witnesses. Verification uses direct enumeration.
#include <algorithm>
#include <array>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
#ifdef PRIME127
constexpr int H=8191, start=4096, stride=32, last=127;
#elif defined(PRIME89)
constexpr int H=4095, start=2048, stride=32, last=89;
#else
constexpr int H=2047, start=1782, stride=16, last=61;
#endif
using Edge=array<int,3>;
mt19937 rng(302);
int main(){
    vector<int> factor(H+1);
    for(int p=2;p<=H;++p)if(!factor[p])
        for(int i=p;i<=H;i+=p)factor[i]=p;
    vector<Edge> edges;
    for(int a=1;a<=H/2;++a)for(int b=a+1;b<2*a;++b)if(a*b%(b-a)==0){
        int c=a*b/(b-a);
        if(c<=H && max({factor[a],factor[b],factor[c]})<=last)edges.push_back({a,b,c});
    }
    vector<int> best;
    for(int h=start;;h=min(h+stride,H)){
        vector<Edge> e;
        vector<vector<int>> inc(H+1);
        for(auto t:edges)if(t[2]<=h){
            for(int v:t)inc[v].push_back(e.size());
            e.push_back(t);
        }
        vector<int> cnt(e.size()),bad,pos(e.size()),w(e.size(),1),on(H+1),age(H+1),cover;
        for(int i=0;i<int(e.size());++i){pos[i]=i;bad.push_back(i);}
        vector<int> lossOf(H+1);
        auto flip=[&](int x){
            on[x]^=1;
            for(int j:inc[x]){
                if(!cnt[j]){
                    bad[pos[j]]=bad.back();
                    pos[bad.back()]=pos[j];
                    bad.pop_back();
                }
                if(cnt[j]==1)for(int y:e[j])if(on[y]!=(y==x))lossOf[y]-=w[j];
                cnt[j]+=on[x]?1:-1;
                if(cnt[j]==1)for(int y:e[j])if(on[y])lossOf[y]+=w[j];
                if(!cnt[j]){pos[j]=bad.size();bad.push_back(j);}
            }
        };
        for(int x:best){flip(x);cover.push_back(x);}
        best.clear();
        for(int step=1;step<=22000;++step){
            if(bad.empty()){
                best=cover;
                int k=rng()%cover.size();
                flip(cover[k]);cover[k]=cover.back();cover.pop_back();
            }
            int x=0,gain=-1;
            if(!bad.empty()){
                auto t=e[bad[rng()%bad.size()]];
                for(int v:t){
                    int g=0;
                    for(int j:inc[v])if(!cnt[j])g+=w[j];
                    if(g>gain || (g==gain && age[v]<age[x])){gain=g;x=v;}
                }
                if(rng()%12==0)x=t[rng()%3];
                flip(x);cover.push_back(x);age[x]=step;
            }
            if(best.empty() || cover.size()<best.size())continue;
            int k=-1,loss=1000000000;
            for(int a=0;a<int(cover.size());++a){
                int v=cover[a],l=0;
                if(v==x)continue;
                l=lossOf[v];
                if(l<loss || (l==loss && age[v]<age[cover[k]])){loss=l;k=a;}
            }
            age[cover[k]]=step;
            flip(cover[k]);cover[k]=cover.back();cover.pop_back();
            for(int j:bad)++w[j];
        }
        sort(best.begin(),best.end());
        cout<<h<<" "<<best.size();
        for(int x:best)cout<<" "<<x;
        cout<<endl;
        if(h==H)break;
    }
}
