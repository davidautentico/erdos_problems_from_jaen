// Verify static prices and release witnesses without replaying greedy choices.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using Edge=array<int,3>;
constexpr int H=50000;
int factor[H+1],chosen[H+1],packed[H+1],stamp;
vector<Edge> layers[318],through[H+1];

int main(int argc,char**argv){
#ifdef NDEBUG
    return 2;
#endif
    if(argc!=3)return 1;
    static_assert(sizeof(int)==4);
    ifstream table(argv[1]),witness(argv[2],ios::binary);
    auto get=[&](){
        int v;
        witness.read(reinterpret_cast<char*>(&v),4);
        assert(witness && v>0 && v<=H);
        return v;
    };
    for(int p=2;p<=H;++p)if(!factor[p])
        for(int i=p;i<=H;i+=p)factor[i]=p;
    // (y-x)(z-x)=x^2. The smaller divisor is strictly below x.
    for(int x=2;x<H/2;++x)if(factor[x]<=317){
        for(int d=1;d<x;++d)if(x*x%d==0){
            int y=x+d,z=x+x*x/d;
            if(z>H)continue;
            int p=max({factor[x],factor[y],factor[z]});
            if(p<=317)layers[p].push_back({x,y,z});
        }
    }
    for(int p=3;p<=317;++p)if(factor[p]==p){
        auto& edges=layers[p];
        sort(edges.begin(),edges.end(),[](Edge a,Edge b){return a[2]<b[2];});
        for(int h=1;p>=5 && h<=H;h+=max(1,h/1024)){
            if(h<p*(p+1)/2)continue;
            int q,r,c,d,m;
            table>>q>>r>>c>>d>>m;
            assert(table && q==p && r==h && c>=d && d>=m && m>=0);
            ++stamp;
            for(int i=0;i<c;++i){
                int v=get();
                assert(v<=h && factor[v]<=p && chosen[v]!=stamp);
                chosen[v]=stamp;
            }
            auto hit=[](Edge e){
                return chosen[e[0]]==stamp||chosen[e[1]]==stamp||chosen[e[2]]==stamp;
            };
            for(auto e:edges){
                if(e[2]>h)break;
                assert(hit(e));
            }
            for(int i=0;i<d;++i){
                int x=get();
                Edge t{get(),get(),get()};
                assert(chosen[x]==stamp && t[2]<=h && count(t.begin(),t.end(),x));
                assert(find(through[x].begin(),through[x].end(),t)!=through[x].end());
                for(int v:t){
                    assert(packed[v]!=stamp);
                    packed[v]=stamp;
                    for(auto e:through[v])if(e[2]<=h)assert(hit(e));
                }
                int hits=0;
                for(auto e:edges){
                    if(e[2]>h)break;
                    hits+=count(e.begin(),e.end(),x);
                }
                assert(hits>=1);
                m-=hits>1;
            }
            assert(m==0);
        }
        for(auto e:edges)for(int v:e)through[v].push_back(e);
    }
    table>>ws;
    assert(table.eof() && witness.peek()==EOF && stamp==141269);
    cout<<stamp<<" static covers verified"<<endl;
}
