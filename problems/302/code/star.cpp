// At a crossing with two free child endpoints, search for a second
// old edge allowing a sole old contact to be repaired at zero cost.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
#include "incidence.hpp"
int main(){
#ifdef NDEBUG
    return 2;
#endif
    for(int p=2;p<=X;++p)if(!factor[p])
        for(int i=p;i<=X;i+=p)factor[i]=p;
    int p,h,a,x,y,z,b,c,count=0,one=0;
    while(cin>>p>>h>>a>>x>>y>>z>>b>>c){
        ++count;
        int end=min(b,c);
        if(a>=end)continue;
        auto at=incident(x,p,end-1);
        assert(!at.empty() && at[0][2]==a);
        if(at.size()>1)end=at[1][2];
        if(end<=max(a,h))continue;
        ++one;
        for(int w:at[0])if(w!=x){
            for(auto t:incident(w,p,end-1)){
                if(find(t.begin(),t.end(),x)!=t.end())continue;
                int l=max({h,a,t[2]}),r=end;
                if(l>=r)continue;
                for(int u:t)if(u!=w){
                    auto other=incident(u,p,r-1);
                    for(auto e:other)if(e!=t){r=min(r,e[2]);break;}
                    if(l>=r)break;
                }
                if(l<r){
                    cout<<p<<" "<<l<<" "<<r<<" "<<x<<" "<<y<<" "<<z<<" "<<w;
                    for(int v:at[0])cout<<" "<<v;
                    for(int v:t)cout<<" "<<v;
                    cout<<"\n";
                }
            }
        }
    }
    assert(cin.eof() && count==52802);
    cerr<<"single old contact "<<one<<endl;
}
