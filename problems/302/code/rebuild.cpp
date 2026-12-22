// Merge smooth ranks without using the inherited density coefficient.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
using W=__int128;
constexpr W grid=W(1000000000000LL)*1000000000000LL;
W mass(int v,int a,int b){
    // Divide before multiplying by the span. Retain the remainder.
    W x=grid*v,y=W(a)*b;
    return (x/y)*(b-a)+(x%y)*(b-a)/y;
}
void print(W x){
    if(x>=10) print(x/10);
    cout<<int(x%10);
}
int main(int argc,char** argv){
#ifdef NDEBUG
    return 2;
#endif
    constexpr int H=63000000,M=17800000;
    vector<int> old(H+1),up(H+1),d(H+1),finalRank(M+1);
    int h=0,rank=0;
    while(cin>>h>>rank && h){
        assert(h>=1 && h<=M && rank>=1 && rank<=h);
        finalRank[h]=rank;
    }
    int q,n;
    while(cin>>q>>n){
        if(!q) break;
        assert(2<=q && q<=5003 && 1<=n && n<=285001);
        vector<int> b(n);
        for(int& x:b) cin>>x;
        assert(cin && b[0]==0 && b.back()<=285000 && is_sorted(b.begin(),b.end()));
        int l,r,v,stop=1;
        W baseline=0;
        while(cin>>l>>r>>v && l){
            assert(stop<=l && l<r && r<=H+1 && v>0 && v<=H);
            fill(d.begin()+l,d.begin()+r,v);
            baseline+=mass(v,l,r);
            stop=r;
        }
        assert(cin);
        W total=0;
        int j=1,prev=0,at=1;
        for(int m=0;m<=H/q;m++){
            int u=up[m],o=old[m];
            for(int i=max(1,m*q),z=min(H+1,(m+1)*q);i<z;++i){
                int split=up[i]+u;
                old[i]+=d[i]+o;
                d[i]=0;
                while(j<n && b[j]<=i) ++j;
                up[i]=max(max(split,old[i]),max(j-1,up[i-1]));
                if(q==5003 && i<=M) up[i]=max(up[i],finalRank[i]);
                assert(up[i]<=i);
                int change=up[i]-split;
                if(change!=prev){
                    if(prev) total+=mass(prev,at,i);
                    at=i;
                    prev=change;
                }
            }
        }
        total+=mass(prev,at,H+1);
        cout<<q<<" "; print(baseline);cout<<" ";print(total);cout<<endl;
    }
    assert(cin && q==0);
    if(argc==2 && std::string(argv[1])=="--inside"){
        W inside=0;
        int excess=0;
        for(int i=1;i<=M;++i){
            finalRank[i]=max(finalRank[i],finalRank[i-1]);
            assert(up[i]>=finalRank[i]);
            excess+=up[i]>finalRank[i];
            inside+=mass(up[i],i,i+1);
        }
        cout<<"inside "; print(inside); cout<<" "<<excess<<" "<<up[M]<<endl;
    }
}
